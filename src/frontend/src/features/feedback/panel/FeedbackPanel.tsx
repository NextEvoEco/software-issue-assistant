import { useState } from "react";

const quickTags = ["relevant", "incomplete", "incorrect", "actionable", "unclear"] as const;
type QuickTag = (typeof quickTags)[number];

export function FeedbackPanel() {
  const [ratingStars, setRatingStars] = useState<number | null>(null);
  const [tags, setTags] = useState<QuickTag[]>([]);
  const [comment, setComment] = useState("");
  const [submitted, setSubmitted] = useState<number | null>(null);

  function toggleTag(tag: QuickTag) {
    setTags((current) => (current.includes(tag) ? current.filter((item) => item !== tag) : [...current, tag]));
  }

  function submit() {
    if (ratingStars === null) {
      return;
    }
    setSubmitted(ratingStars * 2);
  }

  return (
    <section className="feedback-panel" aria-label="Answer feedback">
      <h4>Rate this answer</h4>

      <div className="star-rating" role="radiogroup" aria-label="Star rating">
        {[1, 2, 3, 4, 5].map((star) => (
          <span key={star} className="star-pair">
            <button
              type="button"
              role="radio"
              aria-checked={ratingStars === star - 0.5}
              aria-label={`${star - 0.5} stars`}
              className={ratingStars === star - 0.5 ? "star half active" : "star half"}
              onClick={() => setRatingStars(star - 0.5)}
            >
              ½
            </button>
            <button
              type="button"
              role="radio"
              aria-checked={ratingStars === star}
              aria-label={`${star} stars`}
              className={ratingStars === star ? "star full active" : "star full"}
              onClick={() => setRatingStars(star)}
            >
              ★
            </button>
          </span>
        ))}
      </div>
      {ratingStars !== null ? (
        <p className="muted">Selected {ratingStars} / 5 stars ({ratingStars * 2} / 10)</p>
      ) : null}

      <fieldset className="tag-group">
        <legend>Quick tags</legend>
        {quickTags.map((tag) => (
          <label key={tag} className="tag-option">
            <input type="checkbox" checked={tags.includes(tag)} onChange={() => toggleTag(tag)} /> {tag}
          </label>
        ))}
      </fieldset>

      <label>
        Comment (optional)
        <textarea value={comment} onChange={(event) => setComment(event.target.value)} />
      </label>

      <div className="auth-actions end">
        <button className="primary-button" type="button" disabled={ratingStars === null} onClick={submit}>
          Submit Feedback
        </button>
      </div>

      {submitted !== null ? (
        <div className="callout success">Feedback submitted ({submitted} / 10).</div>
      ) : null}
    </section>
  );
}
