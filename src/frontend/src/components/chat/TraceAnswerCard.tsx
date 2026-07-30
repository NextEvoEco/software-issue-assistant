import type { AnswerResponse } from '../../types/conversation';
import styles from './TraceAnswerCard.module.css';

interface TraceAnswerCardProps {
  response: AnswerResponse;
  expanded: boolean;
  onToggle: () => void;
}

export function TraceAnswerCard({ response, expanded, onToggle }: TraceAnswerCardProps) {
  return (
    <article className={styles.card} data-testid="trace-answer-card">
      {response.lowConfidence ? (
        <div className={styles.warning} role="status">
          Low confidence — review citations carefully before acting.
        </div>
      ) : null}

      <div className={styles.sources}>
        {response.sources.map((source) => (
          <span key={source.fileId} className={styles.sourceTag}>
            {source.fileName}
          </span>
        ))}
      </div>

      <header className={styles.header}>
        <h2>{response.title}</h2>
        <div className={styles.summary}>
          {response.summary.solution ? <p>{response.summary.solution}</p> : null}
          <div className={styles.pills}>
            {response.summary.affectedVersion ? (
              <span>Affected {response.summary.affectedVersion}</span>
            ) : null}
            {response.summary.fixedVersion ? <span>Fixed {response.summary.fixedVersion}</span> : null}
          </div>
        </div>
      </header>

      <button
        type="button"
        className={styles.toggle}
        aria-expanded={expanded}
        onClick={onToggle}
      >
        {expanded ? 'Hide full trace' : 'Show full trace'}
      </button>

      {expanded ? (
        <div className={styles.tree}>
          {response.tree.map((section) => (
            <section key={section.id} className={styles.section} data-section={section.id}>
              <h3>{section.id}</h3>
              {section.fields.map((field) => (
                <div key={field.key} className={styles.field}>
                  <div className={styles.fieldKey}>{field.key}</div>
                  {field.empty || field.entries.length === 0 ? (
                    <p className={styles.empty}>No entries found in indexed files</p>
                  ) : (
                    <ul className={styles.entries}>
                      {field.entries.map((entry) => (
                        <li key={`${entry.citation.segmentId}-${entry.value}`}>
                          <span className={styles.file}>{entry.sourceFileName}</span>
                          <span className={styles.value}>{entry.value}</span>
                          <span className={styles.badges}>
                            <span>Conf {(entry.confidence * 100).toFixed(0)}%</span>
                            <span>Sim {(entry.similarity * 100).toFixed(0)}%</span>
                          </span>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              ))}
            </section>
          ))}
        </div>
      ) : null}

      {/* Explicit g05 exclusion: no rating, assessment, or New Issue controls. */}
    </article>
  );
}
