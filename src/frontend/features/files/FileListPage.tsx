import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Dialog } from '@shared/ui/Dialog';
import { Tag } from '@shared/ui/Tag';
import { TextField } from '@shared/ui/TextField';

import {
  deleteFile,
  DOCUMENT_TYPES,
  documentTypeLabel,
  listFiles,
  type DocumentTypeId,
  type FileListQuery,
  type StoredFileView,
} from './filesApi';

type CoverageFilter = '' | '8plus' | '1to7' | 'zero';

function formatSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function formatWhen(value: string | null): string {
  if (!value) return '—';
  const parsed = new Date(value);
  return Number.isNaN(parsed.getTime()) ? value : parsed.toLocaleString();
}

function coverageQuery(filter: CoverageFilter): Pick<FileListQuery, 'min_coverage' | 'max_coverage'> {
  if (filter === '8plus') return { min_coverage: 8 };
  if (filter === '1to7') return { min_coverage: 1, max_coverage: 7 };
  if (filter === 'zero') return { min_coverage: 0, max_coverage: 0 };
  return {};
}

function statusTone(lifecycle: StoredFileView['lifecycle']): 'success' | 'danger' | 'warning' | 'neutral' {
  if (lifecycle === 'ready') return 'success';
  if (lifecycle === 'error') return 'danger';
  if (lifecycle === 'deleted') return 'warning';
  return 'neutral';
}

export function FileListPage() {
  const { client, user } = useSession();
  const [items, setItems] = useState<StoredFileView[]>([]);
  const [total, setTotal] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [q, setQ] = useState('');
  const [status, setStatus] = useState('');
  const [fields, setFields] = useState<CoverageFilter>('');
  const [documentType, setDocumentType] = useState<DocumentTypeId | ''>('');
  const [applied, setApplied] = useState<FileListQuery>({});
  const [selected, setSelected] = useState<StoredFileView | null>(null);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const [refresh, setRefresh] = useState(0);

  useEffect(() => {
    let cancelled = false;
    void listFiles(applied, client)
      .then((listing) => {
        if (cancelled) return;
        setItems(listing.items);
        setTotal(listing.total);
        setSelected((current) => {
          if (!current) return null;
          return listing.items.find((item) => item.id === current.id) ?? current;
        });
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setError(caught instanceof ApiError ? caught.message : 'Unable to load files.');
        }
      });
    return () => {
      cancelled = true;
    };
  }, [applied, client, refresh]);

  const groups = useMemo(() => {
    if (!selected) return [];
    return ['Problem Profile', 'Cause & Scope', 'Resolution'].map((title) => ({
      title,
      rows: selected.coverage.filter((row) => row.category === title),
    }));
  }, [selected]);

  function applyFilters() {
    setApplied({
      ...(q.trim() ? { q: q.trim() } : {}),
      ...(status ? { status } : {}),
      ...(documentType ? { document_type: documentType } : {}),
      ...coverageQuery(fields),
    });
  }

  function resetFilters() {
    setQ('');
    setStatus('');
    setFields('');
    setDocumentType('');
    setApplied({});
  }

  return (
    <section className="workspace">
      <div className="workspace__topline">
        <div>
          Files <span className="muted">/</span> <strong>File List</strong>
        </div>
        <div className="workspace__top-actions">
          <Tag tone="primary">{total} files</Tag>
          <span>{user?.display_name ?? user?.email}</span>
        </div>
      </div>
      <header className="workspace__hero">
        <div>
          <h1>File List</h1>
          <p className="subtitle">
            Browse uploaded files. Select a row to inspect details, RAG field coverage, processing history, and
            deletion controls in a side panel.
          </p>
        </div>
        <Link className="btn btn--primary" to="/upload">
          Upload Files
        </Link>
      </header>
      <div className="workspace__content">
        {error ? <Callout tone="error">{error}</Callout> : null}
        {notice ? <Callout tone="success">{notice}</Callout> : null}
        <section className="panel">
          <div className="toolbar files-toolbar">
            <TextField label="Search files" value={q} onChange={(event) => setQ(event.target.value)} />
            <label className="field">
              Status
              <select className="field__control" aria-label="Status filter" value={status} onChange={(event) => setStatus(event.target.value)}>
                <option value="">All statuses</option>
                <option value="ready">Ready</option>
                <option value="not_analyzed">Not analyzed</option>
                <option value="error">Error</option>
              </select>
            </label>
            <label className="field">
              Fields
              <select
                className="field__control"
                aria-label="Field filter"
                value={fields}
                onChange={(event) => setFields(event.target.value as CoverageFilter)}
              >
                <option value="">All field counts</option>
                <option value="8plus">8 or more</option>
                <option value="1to7">1 to 7</option>
                <option value="zero">0 fields</option>
              </select>
            </label>
            <label className="field">
              Document type
              <select
                className="field__control"
                aria-label="Document type filter"
                value={documentType}
                onChange={(event) => setDocumentType(event.target.value as DocumentTypeId | '')}
              >
                <option value="">All document types</option>
                {DOCUMENT_TYPES.map((item) => (
                  <option key={item.id} value={item.id}>
                    {item.label}
                  </option>
                ))}
              </select>
            </label>
          </div>
          <div className="form-actions">
            <Button onClick={resetFilters}>Reset</Button>
            <Button variant="primary" onClick={applyFilters}>
              Apply filters
            </Button>
          </div>
        </section>
        <section className="table-card">
          <div className="table-scroll">
            <table aria-label="Uploaded files">
              <thead>
                <tr>
                  <th className="col-type">Doc type</th>
                  <th>File</th>
                  <th className="col-size">Size</th>
                  <th className="col-fields">Fields</th>
                  <th className="col-status">Status</th>
                </tr>
              </thead>
              <tbody>
                {items.map((item) => (
                  <tr
                    key={item.id}
                    className="file-row"
                    tabIndex={0}
                    role="button"
                    aria-label={`View ${item.file_name} details`}
                    onClick={() => setSelected(item)}
                    onKeyDown={(event) => {
                      if (event.key === 'Enter' || event.key === ' ') {
                        event.preventDefault();
                        setSelected(item);
                      }
                    }}
                  >
                    <td>
                      <Tag>{documentTypeLabel(item.document_type)}</Tag>
                    </td>
                    <td>
                      <span className="file-name">{item.file_name}</span>
                      <span className="file-meta">
                        {item.content_type} - uploaded {formatWhen(item.created_at)}
                      </span>
                    </td>
                    <td>{formatSize(item.size_bytes)}</td>
                    <td>
                      <Tag>
                        {item.parsed_count} / {item.field_total}
                      </Tag>
                    </td>
                    <td>
                      <Tag tone={statusTone(item.lifecycle)}>
                        {item.lifecycle === 'ready' ? 'Ready' : item.lifecycle === 'error' ? 'Error' : 'Not analyzed'}
                      </Tag>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
        <Callout>
          File details stay hidden until a user selects a row. The side panel preserves table width and keeps file
          inspection focused.
        </Callout>
      </div>
      {selected ? (
        <>
          <button type="button" className="drawer-backdrop open" aria-label="Close file details" onClick={() => setSelected(null)} />
          <aside className="drawer open" role="dialog" aria-modal="true" aria-labelledby="file-detail-title">
            <div className="drawer-head">
              <div>
                <h2 id="file-detail-title">File Details</h2>
                <div className="muted">{selected.file_name}</div>
              </div>
              <button type="button" className="icon-btn" aria-label="Close file details" onClick={() => setSelected(null)}>
                ×
              </button>
            </div>
            <div className="drawer-body">
              <section className="card">
                <dl className="meta-list">
                  <div className="meta-row">
                    <dt className="muted">File name</dt>
                    <dd>{selected.file_name}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Document type</dt>
                    <dd>
                      {documentTypeLabel(selected.document_type)} ({selected.content_type})
                    </dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Owner</dt>
                    <dd>{selected.owner_email}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Created</dt>
                    <dd>{formatWhen(selected.created_at)}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Size</dt>
                    <dd>{formatSize(selected.size_bytes)}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Chunks</dt>
                    <dd>{selected.chunk_count}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Status</dt>
                    <dd>
                      <Tag tone={statusTone(selected.lifecycle)}>{selected.lifecycle}</Tag>
                    </dd>
                  </div>
                </dl>
              </section>
              <section className="coverage-card" aria-label="RAG field coverage">
                <h2>RAG field coverage</h2>
                <p className="coverage-count">{selected.parsed_count} / 15 fields are populated.</p>
                <div className="progress" aria-hidden="true">
                  <span style={{ width: `${Math.round((selected.parsed_count / 15) * 100)}%` }} />
                </div>
                {groups.map((group) => (
                  <div key={group.title} className="field-group">
                    <div className="group-title">{group.title}</div>
                    {group.rows.map((row) => (
                      <span key={row.field_id} className={`field-chip${row.covered ? ' filled' : ''}`}>
                        {row.field_id}
                      </span>
                    ))}
                  </div>
                ))}
              </section>
              <section className="card" style={{ marginTop: 18 }}>
                <h2>Processing timeline</h2>
                <div className="timeline">
                  <div className="timeline-item">
                    <span className="dot" />
                    <div>
                      <strong>Uploaded</strong>
                      <div className="muted">{formatWhen(selected.uploaded_at ?? selected.created_at)}</div>
                    </div>
                  </div>
                  <div className="timeline-item">
                    <span className="dot" />
                    <div>
                      <strong>Parsed</strong>
                      <div className="muted">{selected.parsed_at ? formatWhen(selected.parsed_at) : 'Waiting for parsing.'}</div>
                    </div>
                  </div>
                  <div className="timeline-item">
                    <span className="dot" />
                    <div>
                      <strong>Indexed</strong>
                      <div className="muted">{selected.indexed_at ? formatWhen(selected.indexed_at) : 'Not indexed yet.'}</div>
                    </div>
                  </div>
                </div>
                <div className="form-actions">
                  <Button variant="danger" onClick={() => setConfirmDelete(true)}>
                    Delete file
                  </Button>
                </div>
              </section>
            </div>
          </aside>
        </>
      ) : null}
      {confirmDelete && selected ? (
        <Dialog
          title="Delete this file?"
          description="The file will be hidden immediately and stays recoverable for 30 days. After 90 days the file content and index are purged."
          onDismiss={() => setConfirmDelete(false)}
          actions={
            <>
              <Button onClick={() => setConfirmDelete(false)}>Cancel</Button>
              <Button
                variant="danger"
                onClick={() => {
                  void deleteFile(selected.id, client)
                    .then(() => {
                      setConfirmDelete(false);
                      setSelected(null);
                      setNotice('File deleted. It remains recoverable for 30 days.');
                      setRefresh((value) => value + 1);
                    })
                    .catch((caught: unknown) => {
                      setConfirmDelete(false);
                      setError(caught instanceof ApiError ? caught.message : 'Unable to delete this file.');
                    });
                }}
              >
                Delete file
              </Button>
            </>
          }
        />
      ) : null}
    </section>
  );
}
