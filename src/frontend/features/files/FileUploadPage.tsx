import { useMemo, useRef, useState, type DragEvent } from 'react';
import { Link } from 'react-router-dom';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Tag } from '@shared/ui/Tag';

import {
  cancelFile,
  DOCUMENT_TYPES,
  documentTypeLabel,
  uploadFile,
  type DocumentTypeId,
  type FileLifecycle,
  type StoredFileView,
} from './filesApi';

const MAX_FILE_BYTES = 20 * 1024 * 1024;
const ALLOWED_EXTENSIONS = ['.md', '.txt', '.pdf', '.docx'];
const STAGES: FileLifecycle[] = ['uploading', 'parsing', 'indexing', 'ready'];

interface QueueItem {
  localId: string;
  fileName: string;
  sizeBytes: number;
  documentType: DocumentTypeId;
  progress: number;
  remote: StoredFileView | null;
  error: string | null;
  showFields: boolean;
  abort: AbortController;
}

function extensionOf(name: string): string {
  const index = name.lastIndexOf('.');
  return index >= 0 ? name.slice(index).toLowerCase() : '';
}

function formatSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function stageStatus(lifecycle: FileLifecycle | 'uploading', stage: FileLifecycle): 'done' | 'active' | 'ready' | '' {
  const order = STAGES.indexOf(stage);
  const current = STAGES.indexOf(lifecycle === 'error' || lifecycle === 'deleted' || lifecycle === 'pending' ? 'uploading' : lifecycle);
  if (lifecycle === 'ready' && stage === 'ready') return 'ready';
  if (current > order) return 'done';
  if (current === order) return lifecycle === 'ready' ? 'ready' : 'active';
  return '';
}

export function FileUploadPage() {
  const { client, user } = useSession();
  const picker = useRef<HTMLInputElement>(null);
  const [documentType, setDocumentType] = useState<DocumentTypeId | null>(null);
  const [queue, setQueue] = useState<QueueItem[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [dragging, setDragging] = useState(false);

  const readyCount = useMemo(() => queue.filter((item) => item.remote?.lifecycle === 'ready').length, [queue]);

  function enqueue(files: FileList | File[]) {
    if (!documentType) {
      setError('Choose one document type before uploading.');
      return;
    }
    setError(null);
    const selected = Array.from(files);
    for (const file of selected) {
      const ext = extensionOf(file.name);
      if (!ALLOWED_EXTENSIONS.includes(ext)) {
        setError('This file type is not supported. Use .md, .txt, .pdf, or .docx.');
        continue;
      }
      if (file.size > MAX_FILE_BYTES) {
        setError('This file exceeds the 20 MB limit.');
        continue;
      }
      const localId = `${file.name}-${file.size}-${Math.random().toString(16).slice(2)}`;
      const abort = new AbortController();
      const item: QueueItem = {
        localId,
        fileName: file.name,
        sizeBytes: file.size,
        documentType,
        progress: 12,
        remote: null,
        error: null,
        showFields: false,
        abort,
      };
      setQueue((current) => [item, ...current]);
      void uploadFile(file, documentType, client, abort.signal)
        .then((remote) => {
          setQueue((current) =>
            current.map((entry) =>
              entry.localId === localId ? { ...entry, remote, progress: 100, showFields: true } : entry,
            ),
          );
        })
        .catch((caught: unknown) => {
          if (abort.signal.aborted) {
            return;
          }
          const message = caught instanceof ApiError ? caught.message : 'Upload failed.';
          setQueue((current) =>
            current.map((entry) => (entry.localId === localId ? { ...entry, error: message, progress: 0 } : entry)),
          );
        });
    }
  }

  function onDrop(event: DragEvent<HTMLElement>) {
    event.preventDefault();
    setDragging(false);
    if (event.dataTransfer.files.length) {
      enqueue(event.dataTransfer.files);
    }
  }

  async function onCancel(item: QueueItem) {
    item.abort.abort();
    if (item.remote?.id) {
      try {
        await cancelFile(item.remote.id, client);
      } catch {
        // The request may already have finished; the queue still drops the in-flight row.
      }
    }
    setQueue((current) => current.filter((entry) => entry.localId !== item.localId));
  }

  return (
    <section className="workspace">
      <div className="workspace__topline">
        <div>
          Files <span className="muted">/</span> <strong>File Upload</strong>
        </div>
        <div className="workspace__top-actions">
          <Tag tone="primary">Upload session</Tag>
          <span>{user?.email}</span>
        </div>
      </div>
      <header className="workspace__hero">
        <div>
          <h1>File Upload</h1>
          <p className="subtitle">Drag files into the upload area and track the current Upload Queue.</p>
        </div>
        <Button variant="primary" onClick={() => picker.current?.click()}>
          Choose files
        </Button>
      </header>
      <div className="workspace__content">
        {error ? <Callout tone="error">{error}</Callout> : null}
        <button
          type="button"
          className={`upload-zone${dragging ? ' upload-zone--active' : ''}`}
          aria-label="File upload drop zone"
          onClick={() => picker.current?.click()}
          onDragOver={(event) => {
            event.preventDefault();
            setDragging(true);
          }}
          onDragLeave={() => setDragging(false)}
          onDrop={onDrop}
        >
          <div className="upload-zone__icon" aria-hidden="true">
            ↑
          </div>
          <div className="upload-title">Drop files here to upload</div>
          <div className="upload-sub">
            or <span>click to choose files</span>
          </div>
          <div className="upload-help">Supports .md - .txt - .pdf - .docx &nbsp;|&nbsp; Max 20 MB per file</div>
          <div className="upload-help">Choose one document type before uploading</div>
        </button>
        <input
          ref={picker}
          className="visually-hidden"
          type="file"
          multiple
          accept=".md,.txt,.pdf,.docx"
          onChange={(event) => {
            if (event.target.files) enqueue(event.target.files);
            event.target.value = '';
          }}
        />
        <div className="format-list" role="radiogroup" aria-label="Document type">
          {DOCUMENT_TYPES.map((item) => (
            <button
              key={item.id}
              type="button"
              role="radio"
              aria-checked={documentType === item.id}
              className={`format-chip${documentType === item.id ? ' format-chip--active' : ''}`}
              onClick={(event) => {
                event.stopPropagation();
                setDocumentType(item.id);
                setError(null);
              }}
            >
              {item.label}
            </button>
          ))}
        </div>
        <div className="queue-head">
          <div className="queue-title">Upload Queue</div>
          <div className="queue-count">
            {queue.length} items{readyCount ? ` · ${readyCount} ready` : ''}
          </div>
        </div>
        <section className="queue">
          {queue.length === 0 ? <p className="muted queue-empty">No files in the queue yet.</p> : null}
          {queue.map((item) => {
            const lifecycle = item.remote?.lifecycle ?? (item.error ? 'error' : 'uploading');
            const parsed = item.remote?.parsed_count ?? 0;
            return (
              <article key={item.localId} className="queue-row">
                <div className="file-head">
                  <div className={`file-icon${lifecycle === 'ready' ? ' file-icon--ready' : ''}`}>
                    {extensionOf(item.fileName).slice(1, 3).toUpperCase() || 'DOC'}
                  </div>
                  <div className="file-copy">
                    <div className="file-title">
                      <strong>{item.fileName}</strong>
                      <span className={`chip chip--${item.documentType}`}>{documentTypeLabel(item.documentType)}</span>
                    </div>
                    <div className="meta">
                      {item.remote?.content_type ?? 'upload'} - {formatSize(item.sizeBytes)}
                    </div>
                  </div>
                  <div className="row-actions">
                    {lifecycle === 'ready' ? (
                      <>
                        <Button
                          onClick={() =>
                            setQueue((current) =>
                              current.map((entry) =>
                                entry.localId === item.localId ? { ...entry, showFields: !entry.showFields } : entry,
                              ),
                            )
                          }
                        >
                          {item.showFields ? 'Hide fields' : 'Show fields'}
                        </Button>
                        <Button onClick={() => setQueue((current) => current.filter((entry) => entry.localId !== item.localId))}>
                          Remove
                        </Button>
                      </>
                    ) : (
                      <Button onClick={() => void onCancel(item)}>Cancel</Button>
                    )}
                  </div>
                </div>
                <ol className="stepper">
                  {STAGES.map((stage, index) => {
                    const state = stageStatus(lifecycle, stage);
                    return (
                      <li key={stage} className={`step step--${state || 'idle'}`}>
                        {index > 0 ? <span className={`line line--${state || 'idle'}`} /> : null}
                        <div className={`node node--${state || 'idle'}`}>{state === 'done' || state === 'ready' ? '✓' : ''}</div>
                        <span>{stage === 'uploading' ? 'Upload' : stage[0]!.toUpperCase() + stage.slice(1)}</span>
                      </li>
                    );
                  })}
                </ol>
                <div className="status">
                  {item.error ? (
                    <Callout tone="error">{item.error}</Callout>
                  ) : lifecycle === 'ready' ? (
                    <div className="ready-line">
                      <div className="ready-state">
                        <span className="ready-label">Ready for Search</span>
                        <span className="muted">
                          {parsed} / 15 fields parsed
                        </span>
                      </div>
                    </div>
                  ) : (
                    <>
                      <div className="progress-line">
                        <span>{lifecycle === 'uploading' ? 'Uploading…' : lifecycle === 'parsing' ? 'Parsing document structure…' : 'Building search index…'}</span>
                        <span>{item.progress}%</span>
                      </div>
                      <div className="progress">
                        <span style={{ width: `${item.progress}%` }} />
                      </div>
                    </>
                  )}
                  {lifecycle === 'ready' && item.showFields && item.remote ? <CoverageGroups coverage={item.remote.coverage} /> : null}
                </div>
              </article>
            );
          })}
        </section>
        <section className="info-grid">
          <div>
            <div className="info-title">Supported Formats</div>
            <div className="format-list">
              {ALLOWED_EXTENSIONS.map((ext) => (
                <span key={ext}>{ext}</span>
              ))}
            </div>
          </div>
          <div>
            <div className="info-title">Document Types</div>
            <div className="format-list">
              {DOCUMENT_TYPES.map((item) => (
                <span key={item.id}>{item.label}</span>
              ))}
            </div>
          </div>
          <div>
            <div className="info-title">After Upload</div>
            <p className="info-body">
              Files are indexed by document type and made available for Problem Trace Search.{' '}
              <Link to="/files">Open the file list</Link>
            </p>
          </div>
        </section>
      </div>
    </section>
  );
}

function CoverageGroups({ coverage }: { coverage: StoredFileView['coverage'] }) {
  const groups = ['Problem Profile', 'Cause & Scope', 'Resolution'];
  return (
    <div className="fields">
      <div className="field-groups">
        {groups.map((group) => (
          <section key={group} className="field-group">
            <div className="field-group-title">{group}</div>
            <div className="field-list">
              {coverage
                .filter((row) => row.category === group)
                .map((row) => (
                  <span key={row.field_id} className={`field-tag${row.covered ? ' field-tag--covered' : ''}`}>
                    {row.field_id}
                  </span>
                ))}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}
