import type { ClarifyingResponse } from '../../types/conversation';
import styles from './ClarifyingCard.module.css';

export function ClarifyingCard({ response }: { response: ClarifyingResponse }) {
  return (
    <article className={styles.card} data-testid="clarifying-card">
      <span className={styles.badge}>CLARIFYING</span>
      <ol className={styles.questions}>
        {response.questions.map((question) => (
          <li key={question}>{question}</li>
        ))}
      </ol>
    </article>
  );
}
