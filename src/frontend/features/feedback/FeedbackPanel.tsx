import { useMemo, useState, type FormEvent } from 'react';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Tag } from '@shared/ui/Tag';
import { TextField } from '@shared/ui/TextField';

import type { SearchResponse } from '../search/searchApi';
import {
  QUICK_TAGS,
  STAR_OPTIONS,
  createIssue,
  submitFeedback,
  type FeedbackRecordView,
  type IssueView,
} from './feedbackApi';

export function FeedbackPanel({ result, query }: { result: SearchResponse; query: string }) {
  const { client } = useSession();
  const [stars, setStars] = useState<number | null>(null);
  const [tags, setTags] = useState<string[]>([]);
  const [comment, setComment] = useState('');
  const [pending, setPending] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [saved, setSaved] = useState<FeedbackRecordView | null>(null);
  const [issueOpen, setIssueOpen] = useState(false);
  const [issue, setIssue] = useState<IssueView | null>(null);
  const [fields, setFields] = useState<Record<string, string>>(() =>
    Object.fromEntries(result.fields.map((row) => [row.field_id, row.value ?? ''])),
  );
  const [linkedEvidence, setLinkedEvidence] = useState(
    result.chunks.map((chunk) => `${chunk.source_file} ${chunk.location}`).join('; '),
  );

  const groups = useMemo(
    () => ['Problem Profile', 'Cause & Scope', 'Resolution'] as const,
    [],
  );

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (stars == null) return;
    setPending(true);
    setError(null);
    try {
      const record = await submitFeedback(
        {
          stars,
          tags,
          ...(comment.trim() ? { comment: comment.trim() } : {}),
          query,
          answer_summary: result.summary,
          field_ids: result.fields.filter((row) => row.covered).map((row) => row.field_id),
        },
        client,
      );
      setSaved(record);
    } catch (caught: unknown) {
      setError(caught instanceof ApiError ? caught.message : 'Unable to save feedback.');
    } finally {
      setPending(false);
    }
  }

  async function onCreateIssue(event: FormEvent) {
    event.preventDefault();
    setPending(true);
    setError(null);
    try {
      const created = await createIssue(
        {
          query,
          answer_summary: result.summary,
          linked_evidence: linkedEvidence,
          fields,
        },
        client,
      );
      setIssue(created);
    } catch (caught: unknown) {
      setError(caught instanceof ApiError ? caught.message : 'Unable to create the issue.');
    } finally {
      setPending(false);
    }
  }

  return (
    <section className="card">
      <h2>Answer feedback</h2>
      {error ? <Callout tone="error">{error}</Callout> : null}
      {saved ? (
        <Callout tone="success">
          Saved as {saved.rating_10.toFixed(1)} / 10
          {saved.self_eval_status === 'completed' && saved.evaluation
            ? `. Self-evaluation: relevance ${saved.evaluation.relevance}, accuracy ${saved.evaluation.accuracy}, completeness ${saved.evaluation.completeness}, traceability ${saved.evaluation.traceability}, actionability ${saved.evaluation.actionability}.`
            : `. Self-evaluation unavailable${saved.self_eval_error ? `: ${saved.self_eval_error}` : '.'}`}
        </Callout>
      ) : (
        <form className="stack" onSubmit={onSubmit}>
          <div>
            <div className="field-label">Rating</div>
            <div className="star-row" role="group" aria-label="Answer rating">
              {STAR_OPTIONS.map((value) => (
                <button
                  key={value}
                  type="button"
                  className="star-btn"
                  aria-pressed={stars === value}
                  aria-label={`${value} stars`}
                  onClick={() => setStars(value)}
                >
                  {value}
                </button>
              ))}
            </div>
          </div>
          <div>
            <div className="field-label">Quick tags</div>
            <div className="tag-cloud">
              {QUICK_TAGS.map((tag) => (
                <button
                  key={tag}
                  type="button"
                  className="tag-toggle"
                  aria-pressed={tags.includes(tag)}
                  onClick={() =>
                    setTags((current) =>
                      current.includes(tag) ? current.filter((item) => item !== tag) : [...current, tag],
                    )
                  }
                >
                  {tag}
                </button>
              ))}
            </div>
          </div>
          <label className="stack">
            <span className="field-label">Comment (optional)</span>
            <textarea value={comment} onChange={(event) => setComment(event.target.value)} rows={3} />
          </label>
          <div className="form-actions">
            <Button type="submit" variant="primary" disabled={stars == null} loading={pending}>
              Submit Feedback
            </Button>
          </div>
        </form>
      )}
      <div className="form-actions">
        <Button onClick={() => setIssueOpen((open) => !open)}>Create New Issue</Button>
      </div>
      {issue ? <Callout tone="success">Issue {issue.id} created</Callout> : null}
      {issueOpen && !issue ? (
        <form className="stack" onSubmit={onCreateIssue}>
          <TextField label="Source query" value={query} readOnly />
          <TextField label="Related answer" value={result.summary} readOnly />
          <TextField
            label="Linked evidence"
            value={linkedEvidence}
            onChange={(event) => setLinkedEvidence(event.target.value)}
          />
          {groups.map((group) => (
            <div key={group} className="field-group">
              <div className="field-group-title">{group}</div>
              {result.fields
                .filter((row) => row.category === group)
                .map((row) => (
                  <label key={row.field_id} className="stack">
                    <span className="field-label">{row.field_id}</span>
                    <textarea
                      value={fields[row.field_id] ?? ''}
                      onChange={(event) =>
                        setFields((current) => ({ ...current, [row.field_id]: event.target.value }))
                      }
                      rows={2}
                    />
                  </label>
                ))}
            </div>
          ))}
          <div className="form-actions">
            <Button type="submit" variant="primary" loading={pending}>
              Save New Issue
            </Button>
          </div>
        </form>
      ) : null}
      {issue ? (
        <p className="muted">
          <Tag>{issue.covered_count} / 15 fields</Tag> Document type {issue.document_type}
        </p>
      ) : null}
    </section>
  );
}
