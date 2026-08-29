import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Tag } from '@shared/ui/Tag';
import { TextField } from '@shared/ui/TextField';

import { loadChatAnalytics, type ChatAnalytics } from './feedbackApi';

const DIMENSIONS = ['relevance', 'accuracy', 'completeness', 'traceability', 'actionability'] as const;

export function ChatHistoryPage() {
  const { client, user } = useSession();
  const [data, setData] = useState<ChatAnalytics | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [q, setQ] = useState('');

  useEffect(() => {
    let cancelled = false;
    void loadChatAnalytics(client)
      .then((summary) => {
        if (!cancelled) setData(summary);
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setError(caught instanceof ApiError ? caught.message : 'Unable to load chat history.');
        }
      });
    return () => {
      cancelled = true;
    };
  }, [client]);

  const items = (data?.items ?? []).filter((item) => {
    if (!q.trim()) return true;
    const haystack = `${item.query} ${item.comment ?? ''} ${item.tags.join(' ')} ${item.id}`.toLowerCase();
    return haystack.includes(q.trim().toLowerCase());
  });

  return (
    <section className="workspace">
      <div className="workspace__topline">
        <div>
          Search <span className="muted">/</span> <strong>Chat History</strong>
        </div>
        <div className="workspace__top-actions">
          <Tag tone="success">Answer rating analytics</Tag>
          <span>{user?.display_name ?? user?.email}</span>
        </div>
      </div>
      <header className="workspace__hero">
        <div>
          <h1>Chat History</h1>
          <p className="subtitle">
            Analyze completed chats by answer rating, AI self-assessment, user tags, and review status.
          </p>
        </div>
        <Link to="/" className="btn btn--primary">
          Open Chat
        </Link>
      </header>
      <div className="workspace__content">
        {error ? <Callout tone="error">{error}</Callout> : null}
        <section className="stat-grid" aria-label="Rating summary">
          <div className="stat">
            <div className="stat__label">Average answer rating</div>
            <div className="stat__value">{data ? data.average_rating.toFixed(1) : '—'}</div>
          </div>
          <div className="stat">
            <div className="stat__label">Rated chats</div>
            <div className="stat__value">{data?.rated_count ?? '—'}</div>
          </div>
          <div className="stat">
            <div className="stat__label">Low score chats</div>
            <div className="stat__value stat__value--danger">{data?.low_score_count ?? '—'}</div>
          </div>
          <div className="stat">
            <div className="stat__label">New issues created</div>
            <div className="stat__value">{data?.new_issues_created ?? '—'}</div>
          </div>
        </section>
        <section className="grid-2">
          <div className="card">
            <h2>Answer Rating Breakdown</h2>
            <div className="metric-list">
              {DIMENSIONS.map((name) => {
                const value = data?.dimension_averages[name] ?? 0;
                return (
                  <div key={name} className="metric-row">
                    <span>{name}</span>
                    <div className="bar">
                      <span style={{ width: `${value * 10}%` }} />
                    </div>
                    <strong>{value.toFixed(1)}</strong>
                  </div>
                );
              })}
            </div>
          </div>
          <div className="card">
            <h2>Weekly Rating Trend</h2>
            <div className="trend" aria-label="Weekly average rating trend">
              {(data?.weekly_trend ?? []).map((point) => (
                <div key={point.day} style={{ height: `${Math.max(24, point.average * 10)}%` }}>
                  {point.average.toFixed(1)}
                </div>
              ))}
            </div>
          </div>
        </section>
        <section className="card">
          <h2>Common Feedback Tags</h2>
          <div className="tag-cloud">
            {Object.entries(data?.tag_counts ?? {}).map(([tag, count]) => (
              <Tag key={tag}>
                {tag} {count}
              </Tag>
            ))}
          </div>
        </section>
        <section className="panel">
          <div className="form-grid" style={{ gridTemplateColumns: '1fr auto' }}>
            <TextField
              label="Search chats"
              value={q}
              onChange={(event) => setQ(event.target.value)}
              placeholder="Search chat, rating note, or tag"
            />
            <Button onClick={() => setQ('')}>Reset</Button>
          </div>
        </section>
        <section className="table-card">
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>Completed</th>
                  <th>Chat</th>
                  <th>Rating</th>
                  <th>Top Tags</th>
                  <th>Self-eval</th>
                </tr>
              </thead>
              <tbody>
                {items.map((item) => (
                  <tr key={item.id}>
                    <td>{new Date(item.created_at).toLocaleString()}</td>
                    <td>
                      <span className="file-name">{item.id}</span>
                      <span className="file-meta">{item.query}</span>
                    </td>
                    <td>
                      <Tag tone={item.rating_10 < 6 ? 'warning' : 'success'}>{item.rating_10.toFixed(1)} / 10</Tag>
                    </td>
                    <td>
                      {item.tags.map((tag) => (
                        <Tag key={tag}>{tag}</Tag>
                      ))}
                    </td>
                    <td>
                      {item.self_eval_status === 'completed' ? (
                        <Tag tone="success">Completed</Tag>
                      ) : (
                        <Tag tone="warning">Unavailable</Tag>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </div>
    </section>
  );
}
