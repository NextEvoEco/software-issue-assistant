import { Link } from 'react-router-dom';
import type { NoResultsResponse } from '../../types/conversation';
import styles from './NoResultsCard.module.css';

interface NoResultsCardProps {
  response: NoResultsResponse;
  onRephrase: () => void;
}

export function NoResultsCard({ response, onRephrase }: NoResultsCardProps) {
  return (
    <article className={styles.card} data-testid="no-results-card">
      <h2>No results</h2>
      <p>{response.message}</p>
      <div className={styles.actions}>
        {response.actions.includes('upload_files') ? (
          <Link to="/files/upload" className={styles.primary} aria-label="Upload files">
            Upload files
          </Link>
        ) : null}
        {response.actions.includes('rephrase_query') ? (
          <button type="button" className={styles.secondary} onClick={onRephrase} aria-label="Rephrase query">
            Rephrase query
          </button>
        ) : null}
      </div>
    </article>
  );
}
