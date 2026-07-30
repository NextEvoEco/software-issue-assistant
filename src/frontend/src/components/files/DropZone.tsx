import { useRef } from 'react';
import styles from './DropZone.module.css';

interface DropZoneProps {
  dragOver: boolean;
  accept: string;
  onDragOverChange: (value: boolean) => void;
  onFilesSelected: (files: FileList | File[]) => void;
}

export function DropZone({ dragOver, accept, onDragOverChange, onFilesSelected }: DropZoneProps) {
  const inputRef = useRef<HTMLInputElement>(null);

  return (
    <div
      className={`${styles.zone} ${dragOver ? styles.dragOver : ''}`}
      onDragOver={(event) => {
        event.preventDefault();
        onDragOverChange(true);
      }}
      onDragLeave={() => onDragOverChange(false)}
      onDrop={(event) => {
        event.preventDefault();
        onDragOverChange(false);
        if (event.dataTransfer.files.length > 0) {
          onFilesSelected(event.dataTransfer.files);
        }
      }}
    >
      <p className={styles.copy}>Drag and drop files here</p>
      <button
        type="button"
        className={styles.primaryButton}
        aria-label="Browse files"
        onClick={() => inputRef.current?.click()}
      >
        Browse files
      </button>
      <input
        ref={inputRef}
        type="file"
        accept={accept}
        multiple
        hidden
        onChange={(event) => {
          if (event.target.files) onFilesSelected(event.target.files);
          event.target.value = '';
        }}
      />
    </div>
  );
}
