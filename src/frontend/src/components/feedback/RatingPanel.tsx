import { FEEDBACK_TAG_LABELS, FEEDBACK_TAGS, MAX_COMMENT_LENGTH } from '../../constants/feedback';
import type { FeedbackTag } from '../../constants/feedback';
import type { AssessmentView } from '../../types/feedback';
import styles from './RatingPanel.module.css';

interface StarRatingProps {
  value: number | null;
  hoverValue: number | null;
  disabled?: boolean;
  onChange: (value: number) => void;
  onHover: (value: number | null) => void;
}

function StarRating({ value, hoverValue, disabled, onChange, onHover }: StarRatingProps) {
  const display = hoverValue ?? value ?? 0;

  return (
    <div
      className={styles.stars}
      role="slider"
      aria-label="Answer rating"
      aria-valuemin={1}
      aria-valuemax={10}
      aria-valuenow={value ?? undefined}
      tabIndex={disabled ? -1 : 0}
      onKeyDown={(event) => {
        if (disabled || value == null && event.key !== 'ArrowRight' && event.key !== 'ArrowUp') {
          if (disabled) return;
        }
        if (disabled) return;
        const current = value ?? 0;
        if (event.key === 'ArrowRight' || event.key === 'ArrowUp') {
          event.preventDefault();
          onChange(Math.min(10, current + 1 || 1));
        }
        if (event.key === 'ArrowLeft' || event.key === 'ArrowDown') {
          event.preventDefault();
          onChange(Math.max(1, current - 1));
        }
      }}
    >
      {[1, 2, 3, 4, 5].map((star) => {
        const fullAt = star * 2;
        const halfAt = fullAt - 1;
        const fill =
          display >= fullAt ? 'full' : display >= halfAt ? 'half' : 'empty';
        return (
          <span key={star} className={styles.starWrap}>
            <button
              type="button"
              className={styles.halfHit}
              aria-label={`${halfAt} of 10`}
              disabled={disabled}
              onMouseEnter={() => onHover(halfAt)}
              onMouseLeave={() => onHover(null)}
              onClick={() => onChange(halfAt)}
            />
            <button
              type="button"
              className={styles.fullHit}
              aria-label={`${fullAt} of 10`}
              disabled={disabled}
              onMouseEnter={() => onHover(fullAt)}
              onMouseLeave={() => onHover(null)}
              onClick={() => onChange(fullAt)}
            />
            <span className={`${styles.star} ${styles[fill]}`} aria-hidden>
              ★
            </span>
          </span>
        );
      })}
      <span className={styles.score}>{value != null ? `${value}/10` : '—'}</span>
    </div>
  );
}

interface AssessmentPanelProps {
  assessment: AssessmentView | null;
  status: string | null;
  onRetry?: () => void;
}

export function AssessmentPanel({ assessment, status, onRetry }: AssessmentPanelProps) {
  if (!status && !assessment) return null;
  const phase = assessment?.status ?? status ?? 'pending';
  const overall = assessment?.overall ?? 0;
  const pct = Math.round(overall * 100);

  return (
    <section className={styles.assessment} data-testid="assessment-panel" aria-live="polite">
      <header className={styles.assessmentHeader}>
        <h3>AI self-assessment</h3>
        <span className={styles.status}>{phase}</span>
      </header>

      {phase === 'pending' || phase === 'running' ? (
        <p className={styles.pending}>Evaluating answer quality…</p>
      ) : null}

      {phase === 'failure' ? (
        <div className={styles.failure}>
          <p>{assessment?.error ?? 'Assessment failed'}</p>
          {onRetry ? (
            <button type="button" className={styles.retry} onClick={onRetry}>
              Retry assessment
            </button>
          ) : null}
        </div>
      ) : null}

      {phase === 'success' && assessment ? (
        <div className={styles.successGrid}>
          <div
            className={styles.donut}
            style={{ ['--pct' as string]: `${pct}%` }}
            role="img"
            aria-label={`Overall ${pct}%`}
          >
            <span>{pct}%</span>
          </div>
          <ul className={styles.bars}>
            {Object.entries(assessment.dimensions).map(([key, value]) => (
              <li key={key}>
                <span>{key}</span>
                <div className={styles.barTrack}>
                  <div
                    className={styles.barFill}
                    style={{ width: `${Math.round((value ?? 0) * 100)}%` }}
                  />
                </div>
                <span>{value == null ? '—' : Math.round(value * 100)}</span>
              </li>
            ))}
          </ul>
          {assessment.notes ? <p className={styles.notes}>{assessment.notes}</p> : null}
        </div>
      ) : null}
    </section>
  );
}

export interface RatingPanelProps {
  rating: number | null;
  hoverRating: number | null;
  tags: FeedbackTag[];
  comment: string;
  error: string | null;
  phase: string;
  canSubmit: boolean;
  assessment: AssessmentView | null;
  assessmentStatus: string | null;
  onRating: (value: number) => void;
  onHover: (value: number | null) => void;
  onToggleTag: (tag: FeedbackTag) => void;
  onComment: (value: string) => void;
  onSubmit: () => void;
  onRetryAssessment?: () => void;
}

export function RatingPanel({
  rating,
  hoverRating,
  tags,
  comment,
  error,
  phase,
  canSubmit,
  assessment,
  assessmentStatus,
  onRating,
  onHover,
  onToggleTag,
  onComment,
  onSubmit,
  onRetryAssessment,
}: RatingPanelProps) {
  const submitted = phase === 'submitted';
  const submitting = phase === 'submitting';

  return (
    <section className={styles.panel} data-testid="rating-panel">
      {submitted ? (
        <p className={styles.thanks} role="status">
          Thanks — your feedback was saved.
        </p>
      ) : (
        <>
          <header className={styles.header}>
            <h3>Rate this answer</h3>
            <p>Half-star steps map to a 1–10 score.</p>
          </header>

          <StarRating
            value={rating}
            hoverValue={hoverRating}
            disabled={submitting}
            onChange={onRating}
            onHover={onHover}
          />

          <div className={styles.tags} role="group" aria-label="Feedback tags">
            {FEEDBACK_TAGS.map((tag) => {
              const selected = tags.includes(tag);
              return (
                <button
                  key={tag}
                  type="button"
                  className={selected ? styles.tagOn : styles.tag}
                  aria-pressed={selected}
                  disabled={submitting}
                  onClick={() => onToggleTag(tag)}
                >
                  {FEEDBACK_TAG_LABELS[tag]}
                </button>
              );
            })}
          </div>

          <label className={styles.comment}>
            <span>Comment (optional)</span>
            <textarea
              value={comment}
              maxLength={MAX_COMMENT_LENGTH}
              disabled={submitting}
              onChange={(event) => onComment(event.target.value)}
              rows={3}
              placeholder="What should improve?"
            />
            <span className={styles.counter}>
              {comment.length}/{MAX_COMMENT_LENGTH}
            </span>
          </label>

          {error ? (
            <p className={styles.error} role="alert">
              {error}
            </p>
          ) : null}

          <button
            type="button"
            className={styles.submit}
            disabled={!canSubmit}
            onClick={onSubmit}
          >
            {submitting ? 'Submitting…' : 'Submit Feedback'}
          </button>
        </>
      )}

      {submitted ? (
        <AssessmentPanel
          assessment={assessment}
          status={assessmentStatus}
          onRetry={onRetryAssessment}
        />
      ) : null}
    </section>
  );
}
