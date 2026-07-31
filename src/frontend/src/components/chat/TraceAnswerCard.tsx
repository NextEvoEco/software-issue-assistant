import { useAnswerFeedback } from '../../hooks/useAnswerFeedback';
import type { AnswerResponse } from '../../types/conversation';
import { RatingPanel } from '../feedback/RatingPanel';
import styles from './TraceAnswerCard.module.css';

interface TraceAnswerCardProps {
  response: AnswerResponse;
  expanded: boolean;
  onToggle: () => void;
  onNewIssue?: () => void;
}

export function TraceAnswerCard({
  response,
  expanded,
  onToggle,
  onNewIssue,
}: TraceAnswerCardProps) {
  const feedback = useAnswerFeedback(response);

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

      <div className={styles.toolbar}>
        <button
          type="button"
          className={styles.toggle}
          aria-expanded={expanded}
          onClick={onToggle}
        >
          {expanded ? 'Hide full trace' : 'Show full trace'}
        </button>
        {feedback.eligible && onNewIssue ? (
          <button type="button" className={styles.newIssue} onClick={onNewIssue}>
            New Issue
          </button>
        ) : null}
      </div>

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

      {feedback.eligible ? (
        <RatingPanel
          rating={feedback.state.rating}
          hoverRating={feedback.state.hoverRating}
          tags={feedback.state.tags}
          comment={feedback.state.comment}
          error={feedback.state.error}
          phase={feedback.state.phase}
          canSubmit={feedback.canSubmit}
          assessment={feedback.state.assessment}
          assessmentStatus={feedback.state.assessmentStatus}
          onRating={feedback.setRating}
          onHover={feedback.setHoverRating}
          onToggleTag={feedback.toggleTag}
          onComment={feedback.setComment}
          onSubmit={() => {
            void feedback.submit();
          }}
          onRetryAssessment={() => {
            void feedback.retryAssessment();
          }}
        />
      ) : null}
    </article>
  );
}
