import { formatBytes } from '../../lib/fileValidation';
import type { QueueItem } from '../../types/files';
import { UploadStepper } from './UploadStepper';
import styles from './UploadQueueCard.module.css';

interface UploadQueueCardProps {
  item: QueueItem;
  onRetry: () => void;
}

export function UploadQueueCard({ item, onRetry }: UploadQueueCardProps) {
  return (
    <article className={styles.card}>
      <div className={styles.meta}>
        <strong>{item.name}</strong>
        <span>{formatBytes(item.size)}</span>
        <span className={styles.tag}>{item.type}</span>
      </div>
      <UploadStepper item={item} />
      {item.stage === 'error' ? (
        <div className={styles.errorRow}>
          <p>{item.error ?? 'Upload failed'}</p>
          <button type="button" aria-label={`Retry ${item.name}`} onClick={onRetry}>
            Retry
          </button>
        </div>
      ) : null}
      {item.stage === 'ready' && item.parsedFields.length > 0 ? (
        <div className={styles.fields}>
          {item.parsedFields.slice(0, 3).map((field) => (
            <span key={field} className={styles.chip}>
              {field}
            </span>
          ))}
          {item.parsedFields.length > 3 ? (
            <span className={styles.chip}>+{item.parsedFields.length - 3}</span>
          ) : null}
        </div>
      ) : null}
    </article>
  );
}
