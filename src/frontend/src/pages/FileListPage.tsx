import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { listFiles } from '../api/filesApi';
import { FILE_LIST_PAGE_SIZE } from '../constants/fileUpload';
import { FileFilters } from '../components/files/FileFilters';
import { FileListRow } from '../components/files/FileListRow';
import type { FileListFilters, UploadedFileSummary } from '../types/files';
import styles from './FileListPage.module.css';

export function FileListPage() {
  const [files, setFiles] = useState<UploadedFileSummary[]>([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [filters, setFilters] = useState<FileListFilters>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [expanded, setExpanded] = useState<Record<string, boolean>>({});

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    void listFiles({ ...filters, page, limit: FILE_LIST_PAGE_SIZE })
      .then((response) => {
        if (cancelled) return;
        setFiles(response.files);
        setTotal(response.total);
        setError(null);
      })
      .catch((fetchError: Error) => {
        if (cancelled) return;
        setError(fetchError.message);
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [filters, page]);

  const totalPages = Math.max(1, Math.ceil(total / FILE_LIST_PAGE_SIZE));

  return (
    <div className={styles.page}>
      <header className={styles.header}>
        <div className={styles.titleRow}>
          <h1>File List</h1>
          <span className={styles.count}>{total} files</span>
        </div>
        <Link to="/files/upload" className={styles.primaryButton} aria-label="Upload Files">
          Upload Files
        </Link>
      </header>
      <div className={styles.body}>
        <FileFilters
          value={filters}
          onChange={(next) => {
            setPage(1);
            setFilters(next);
          }}
        />
        <section className={styles.card}>
          {loading ? <p className={styles.state}>Loading files…</p> : null}
          {error ? <p className={styles.error}>{error}</p> : null}
          {!loading && !error && files.length === 0 ? (
            <p className={styles.state}>No files found.</p>
          ) : null}
          {files.map((file) => (
            <FileListRow
              key={file.id}
              file={file}
              expanded={Boolean(expanded[file.id])}
              onToggleExpand={() =>
                setExpanded((current) => ({ ...current, [file.id]: !current[file.id] }))
              }
            />
          ))}
        </section>
        <div className={styles.pagination}>
          <button type="button" disabled={page <= 1} onClick={() => setPage((value) => value - 1)}>
            Previous
          </button>
          <span>
            Page {page} of {totalPages}
          </span>
          <button
            type="button"
            disabled={page >= totalPages}
            onClick={() => setPage((value) => value + 1)}
          >
            Next
          </button>
        </div>
      </div>
    </div>
  );
}
