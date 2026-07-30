import { formatBytes } from '../../lib/fileValidation';
import type { UploadedFileSummary } from '../../types/files';
import styles from './FileListRow.module.css';

interface FileListRowProps {
  file: UploadedFileSummary;
  expanded: boolean;
  onToggleExpand: () => void;
}

export function FileListRow({ file, expanded, onToggleExpand }: FileListRowProps) {
  const analyzed = file.stage === 'ready' && file.parsedFields.length > 0;
  const visibleFields = expanded ? file.parsedFields : file.parsedFields.slice(0, 3);
  const overflow = file.parsedFields.length - visibleFields.length;

  return (
    <article className={styles.row}>
      <div className={styles.tile}>{file.type}</div>
      <div className={styles.content}>
        <button type="button" className={styles.name} aria-label={`Open ${file.name}`}>
          {file.name}
        </button>
        <p className={styles.meta}>
          {file.mime} · {formatBytes(file.size)} · {new Date(file.uploadedAt).toLocaleString()}
        </p>
      </div>
      <div className={styles.status}>
        {!analyzed ? (
          <span className={styles.badge}>Not analyzed</span>
        ) : (
          <div className={styles.fields}>
            {visibleFields.map((field) => (
              <span key={field} className={styles.chip}>
                {field}
              </span>
            ))}
            {!expanded && overflow > 0 ? (
              <button type="button" className={styles.chipButton} onClick={onToggleExpand}>
                +{overflow}
              </button>
            ) : null}
          </div>
        )}
      </div>
    </article>
  );
}
