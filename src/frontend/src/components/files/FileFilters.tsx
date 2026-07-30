import type { FileListFilters, FileType } from '../../types/files';
import styles from './FileFilters.module.css';

const FILE_TYPES: FileType[] = ['PDF', 'DOCX', 'PPTX', 'XLSX', 'TXT', 'MD'];

interface FileFiltersProps {
  value: FileListFilters;
  onChange: (next: FileListFilters) => void;
}

export function FileFilters({ value, onChange }: FileFiltersProps) {
  return (
    <div className={styles.filters}>
      <input
        aria-label="Search files"
        placeholder="Search filename"
        value={value.search ?? ''}
        onChange={(event) => onChange({ ...value, search: event.target.value || undefined })}
      />
      <select
        aria-label="Filter by file type"
        value={value.fileType ?? ''}
        onChange={(event) =>
          onChange({ ...value, fileType: (event.target.value as FileType) || undefined })
        }
      >
        <option value="">All types</option>
        {FILE_TYPES.map((type) => (
          <option key={type} value={type}>
            {type}
          </option>
        ))}
      </select>
      <input
        aria-label="Filter by document type"
        placeholder="Document type"
        value={value.documentType ?? ''}
        onChange={(event) =>
          onChange({ ...value, documentType: event.target.value || undefined })
        }
      />
      <input
        aria-label="Start date"
        type="date"
        value={value.startDate?.slice(0, 10) ?? ''}
        onChange={(event) =>
          onChange({
            ...value,
            startDate: event.target.value ? `${event.target.value}T00:00:00.000Z` : undefined,
          })
        }
      />
      <input
        aria-label="End date"
        type="date"
        value={value.endDate?.slice(0, 10) ?? ''}
        onChange={(event) =>
          onChange({
            ...value,
            endDate: event.target.value ? `${event.target.value}T23:59:59.999Z` : undefined,
          })
        }
      />
    </div>
  );
}
