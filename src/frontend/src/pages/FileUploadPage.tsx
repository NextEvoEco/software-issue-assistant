import { useCallback, useReducer, useState } from 'react';
import { Link } from 'react-router-dom';
import { uploadFiles } from '../api/filesApi';
import { FILE_ACCEPT } from '../constants/fileUpload';
import { useFileStatusSSE } from '../hooks/useFileStatusSSE';
import { detectFileType, validateSelectedFiles } from '../lib/fileValidation';
import { isTerminalStage, uploadQueueReducer } from '../state/uploadQueue';
import type { FileStatusEvent, QueueItem } from '../types/files';
import { DropZone } from '../components/files/DropZone';
import { UploadQueueCard } from '../components/files/UploadQueueCard';
import styles from './FileUploadPage.module.css';

function createQueueItem(file: File): QueueItem {
  return {
    localId: crypto.randomUUID(),
    file,
    name: file.name,
    size: file.size,
    type: detectFileType(file.name) ?? 'TXT',
    stage: 'upload',
    progress: 0,
    parsedFields: [],
  };
}

function QueueWatcher({
  item,
  onEvent,
}: {
  item: QueueItem;
  onEvent: (localId: string, event: FileStatusEvent) => void;
}) {
  useFileStatusSSE(item.id, Boolean(item.id) && !isTerminalStage(item.stage), (event) =>
    onEvent(item.localId, event),
  );
  return null;
}

export function FileUploadPage() {
  const [queue, dispatch] = useReducer(uploadQueueReducer, [] as QueueItem[]);
  const [dragOver, setDragOver] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleFiles = useCallback(
    async (files: FileList | File[]) => {
      const selected = Array.from(files);
      const issues = validateSelectedFiles(selected, queue.length);
      if (issues.length > 0) {
        setError(issues.map((issue) => issue.message).join(' '));
        return;
      }
      setError(null);
      const items = selected.map(createQueueItem);
      dispatch({ type: 'add', items });

      try {
        const response = await uploadFiles(
          items.map((item) => item.file!),
          (percent) => {
            items.forEach((item) => {
              dispatch({ type: 'patch', localId: item.localId, patch: { progress: percent } });
            });
          },
        );
        response.uploads.forEach((upload, index) => {
          const item = items[index];
          if (!item) return;
          dispatch({
            type: 'patch',
            localId: item.localId,
            patch: { id: upload.id, stage: 'upload', progress: 100 },
          });
        });
      } catch (uploadError) {
        items.forEach((item) => {
          dispatch({
            type: 'patch',
            localId: item.localId,
            patch: {
              stage: 'error',
              error: uploadError instanceof Error ? uploadError.message : 'Upload failed',
            },
          });
        });
      }
    },
    [queue.length],
  );

  const handleStatus = useCallback((localId: string, event: FileStatusEvent) => {
    dispatch({
      type: 'patch',
      localId,
      patch: {
        stage: event.stage,
        progress: event.progress,
        parsedFields: event.parsedFields,
        error: event.error,
      },
    });
  }, []);

  const retryItem = useCallback(
    async (item: QueueItem) => {
      if (!item.file) return;
      dispatch({
        type: 'patch',
        localId: item.localId,
        patch: { stage: 'upload', progress: 0, error: undefined, parsedFields: [] },
      });
      await handleFiles([item.file]);
    },
    [handleFiles],
  );

  return (
    <div className={styles.page}>
      <header className={styles.header}>
        <h1>File Upload</h1>
        <Link to="/files" className={styles.secondaryButton} aria-label="View File List">
          View File List
        </Link>
      </header>
      <div className={styles.body}>
        <DropZone
          dragOver={dragOver}
          accept={FILE_ACCEPT}
          onDragOverChange={setDragOver}
          onFilesSelected={handleFiles}
        />
        {error ? <p className={styles.error}>{error}</p> : null}
        <div className={styles.queue}>
          {queue.map((item) => (
            <div key={item.localId}>
              <QueueWatcher item={item} onEvent={handleStatus} />
              <UploadQueueCard item={item} onRetry={() => void retryItem(item)} />
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
