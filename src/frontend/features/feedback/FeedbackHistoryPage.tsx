import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Tag } from '@shared/ui/Tag';
import { TextField } from '@shared/ui/TextField';

import { listIssues, statusLabel, type IssueHistory, type IssueView } from './feedbackApi';

type FieldFilter = '' | '5plus' | '1to4' | 'zero';

export function FeedbackHistoryPage() {
  const { client, user } = useSession();
  const [data, setData] = useState<IssueHistory | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [q, setQ] = useState('');
  const [creator, setCreator] = useState('');
  const [status, setStatus] = useState('');
  const [fields, setFields] = useState<FieldFilter>('');
  const [applied, setApplied] = useState<{ q?: string; creator?: string; status?: string; min_fields?: number; max_fields?: number }>({});
  const [selected, setSelected] = useState<IssueView | null>(null);

  useEffect(() => {
    let cancelled = false;
    void listIssues(applied, client)
      .then((listing) => {
        if (!cancelled) {
          setData(listing);
          setSelected((current) => {
            if (!current) return null;
            return listing.items.find((item) => item.id === current.id) ?? current;
          });
        }
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setError(caught instanceof ApiError ? caught.message : 'Unable to load feedback history.');
        }
      });
    return () => {
      cancelled = true;
    };
  }, [applied, client]);

  const groups = useMemo(() => {
    if (!selected) return [];
    return ['Problem Profile', 'Cause & Scope', 'Resolution'].map((title) => ({
      title,
      rows: selected.fields.filter((row) => row.category === title),
    }));
  }, [selected]);

  function applyFilters() {
    const next: typeof applied = {};
    if (q.trim()) next.q = q.trim();
    if (creator) next.creator = creator;
    if (status) next.status = status;
    if (fields === '5plus') next.min_fields = 5;
    if (fields === '1to4') {
      next.min_fields = 1;
      next.max_fields = 4;
    }
    if (fields === 'zero') {
      next.min_fields = 0;
      next.max_fields = 0;
    }
    setApplied(next);
  }

  return (
    <section className="workspace">
      <div className="workspace__topline">
        <div>
          Search <span className="muted">/</span> <strong>Feedback History</strong>
        </div>
        <div className="workspace__top-actions">
          <Tag tone="primary">All authenticated users</Tag>
          <span>{user?.display_name ?? user?.email}</span>
        </div>
      </div>
      <header className="workspace__hero">
        <div>
          <h1>Feedback History</h1>
          <p className="subtitle">Track New Issue records created from Issue Trace Chat. Click a row to view details.</p>
        </div>
        <Link to="/" className="btn btn--primary">
          + New Issue
        </Link>
      </header>
      <div className="workspace__content">
        {error ? <Callout tone="error">{error}</Callout> : null}
        <section className="stat-grid" aria-label="Issue summary">
          <div className="stat">
            <div className="stat__label">Created by me</div>
            <div className="stat__value">{data?.created_by_me ?? '—'}</div>
          </div>
          <div className="stat">
            <div className="stat__label">Team issues</div>
            <div className="stat__value">{data?.team_count ?? '—'}</div>
          </div>
          <div className="stat">
            <div className="stat__label">Open</div>
            <div className="stat__value">{data?.open_count ?? '—'}</div>
          </div>
          <div className="stat">
            <div className="stat__label">Fields captured</div>
            <div className="stat__value">{data?.fields_captured ?? '—'}</div>
          </div>
        </section>
        <section className="panel">
          <div className="form-grid">
            <TextField label="Search" value={q} onChange={(event) => setQ(event.target.value)} placeholder="Search issue or creator" />
            <label className="field">
              <span>Creator</span>
              <select className="field__control" value={creator} onChange={(event) => setCreator(event.target.value)}>
                <option value="">All creators</option>
                <option value="me">Me</option>
              </select>
            </label>
            <label className="field">
              <span>Fields</span>
              <select className="field__control" value={fields} onChange={(event) => setFields(event.target.value as FieldFilter)}>
                <option value="">All field counts</option>
                <option value="5plus">5 or more</option>
                <option value="1to4">1 to 4</option>
                <option value="zero">0 fields</option>
              </select>
            </label>
            <label className="field">
              <span>Status</span>
              <select className="field__control" value={status} onChange={(event) => setStatus(event.target.value)}>
                <option value="">All statuses</option>
                <option value="open">Open</option>
                <option value="triaged">Triaged</option>
                <option value="linked">Linked to issue</option>
                <option value="closed">Closed</option>
              </select>
            </label>
          </div>
          <div className="form-actions">
            <Button
              onClick={() => {
                setQ('');
                setCreator('');
                setStatus('');
                setFields('');
                setApplied({});
              }}
            >
              Reset
            </Button>
            <Button variant="primary" onClick={applyFilters}>
              Apply filters
            </Button>
          </div>
        </section>
        <section className="table-card">
          <div className="table-scroll">
            <table aria-label="Feedback history">
              <thead>
                <tr>
                  <th>Created</th>
                  <th>Created by</th>
                  <th>Issue</th>
                  <th>Fields</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {(data?.items ?? []).map((item) => (
                  <tr
                    key={item.id}
                    className="file-row"
                    tabIndex={0}
                    role="button"
                    aria-label={`View feedback ${item.id}`}
                    onClick={() => setSelected(item)}
                    onKeyDown={(event) => {
                      if (event.key === 'Enter' || event.key === ' ') {
                        event.preventDefault();
                        setSelected(item);
                      }
                    }}
                  >
                    <td>{new Date(item.created_at).toLocaleString()}</td>
                    <td>{item.actor_name}</td>
                    <td>
                      <span className="file-name">{item.id}</span>
                      <span className="file-meta">{item.title}</span>
                    </td>
                    <td>
                      <Tag>{item.covered_count} / 15</Tag>
                    </td>
                    <td>
                      <Tag>{statusLabel(item.status)}</Tag>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
        <Callout>Feedback details stay hidden until a user selects a row.</Callout>
      </div>
      {selected ? (
        <>
          <button type="button" className="drawer-backdrop open" aria-label="Close feedback details" onClick={() => setSelected(null)} />
          <aside className="drawer open" role="dialog" aria-modal="true" aria-labelledby="feedback-detail-title">
            <div className="drawer-head">
              <div>
                <h2 id="feedback-detail-title">Feedback Details</h2>
                <div className="muted">{selected.id}</div>
              </div>
              <button type="button" className="icon-btn" aria-label="Close feedback details" onClick={() => setSelected(null)}>
                ×
              </button>
            </div>
            <div className="drawer-body">
              <section className="card">
                <dl className="meta-list">
                  <div className="meta-row">
                    <dt className="muted">Issue ID</dt>
                    <dd>{selected.id}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Document type</dt>
                    <dd>{selected.document_type}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Created by</dt>
                    <dd>{selected.actor_name}</dd>
                  </div>
                  <div className="meta-row">
                    <dt className="muted">Created</dt>
                    <dd>{new Date(selected.created_at).toLocaleString()}</dd>
                  </div>
                </dl>
              </section>
              <section className="coverage-card" aria-label="RAG field coverage">
                <h2>RAG field coverage</h2>
                <p className="coverage-count">{selected.covered_count} / 15 fields are populated.</p>
                {groups.map((group) => (
                  <div key={group.title} className="field-group">
                    <div className="group-title">{group.title}</div>
                    {group.rows.map((row) => (
                      <span key={row.field_id} className={`field-chip${row.covered ? ' filled' : ''}`}>
                        {row.field_id}
                      </span>
                    ))}
                  </div>
                ))}
              </section>
              {selected.fields.map((row) =>
                row.value ? (
                  <section key={row.field_id} className="form-section">
                    <span className="field-label">{row.field_id}</span>
                    <p>{row.value}</p>
                  </section>
                ) : null,
              )}
            </div>
          </aside>
        </>
      ) : null}
    </section>
  );
}
