import { useEffect, useState } from 'react';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Tag } from '@shared/ui/Tag';

import { AdminPageFrame } from './AdminPageFrame';
import { listAudit, type AuditListResponse } from './adminApi';

const ACTION_OPTIONS = [
  { value: '', label: 'All' },
  { value: 'login_succeeded', label: 'Sign in' },
  { value: 'logout', label: 'Sign out' },
  { value: 'account_created', label: 'Account change' },
  { value: 'account_status_changed', label: 'Account change' },
  { value: 'role_changed', label: 'Permission change' },
  { value: 'password_reset', label: 'Account change' },
];

export function AuditLogPage() {
  const { client } = useSession();
  const [listing, setListing] = useState<AuditListResponse | null>(null);
  const [range, setRange] = useState('90d');
  const [eventType, setEventType] = useState('');
  const [actor, setActor] = useState('');
  const [result, setResult] = useState('');
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    void listAudit(
      {
        range,
        ...(eventType ? { event_type: eventType } : {}),
        ...(actor ? { actor_email: actor } : {}),
        ...(result ? { result } : {}),
      },
      client,
    )
      .then((data) => {
        if (!cancelled) setListing(data);
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setError(caught instanceof ApiError ? caught.message : 'Unable to load the audit log.');
        }
      });
    return () => {
      cancelled = true;
    };
  }, [actor, client, eventType, range, result]);

  const actors = Array.from(
    new Set((listing?.events ?? []).map((event) => event.actor_email).filter(Boolean)),
  ) as string[];

  function exportCsv() {
    const rows = [
      ['Timestamp', 'User', 'Action Type', 'Details', 'IP Address', 'Result'],
      ...(listing?.events ?? []).map((event) => [
        event.occurred_at,
        event.actor_email ?? '',
        event.event_type,
        event.detail ?? '',
        event.ip_address ?? '',
        event.result,
      ]),
    ];
    const csv = rows.map((row) => row.map((cell) => `"${cell.replaceAll('"', '""')}"`).join(',')).join('\n');
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'audit-log.csv';
    link.click();
    URL.revokeObjectURL(url);
  }

  return (
    <AdminPageFrame
      crumb="Audit Log"
      title="Audit Log"
      subtitle="Review system activity records retained for 90 days."
    >
      {error ? <Callout tone="error">{error}</Callout> : null}
      <section className="stat-grid" aria-label="Audit totals">
        <div className="stat">
          <div className="stat__label">Total records</div>
          <div className="stat__value">{listing?.summary.total ?? '—'}</div>
        </div>
        <div className="stat">
          <div className="stat__label">Successful</div>
          <div className="stat__value stat__value--success">{listing?.summary.successful ?? '—'}</div>
        </div>
        <div className="stat">
          <div className="stat__label">Failed</div>
          <div className="stat__value stat__value--danger">{listing?.summary.failed ?? '—'}</div>
        </div>
        <div className="stat">
          <div className="stat__label">Users</div>
          <div className="stat__value">{listing?.summary.users ?? '—'}</div>
        </div>
      </section>

      <section className="panel">
        <div className="form-grid">
          <label className="field">
            Time range
            <select className="field__control" value={range} onChange={(event) => setRange(event.target.value)}>
              <option value="7d">Last 7 days</option>
              <option value="30d">Last 30 days</option>
              <option value="90d">Last 90 days</option>
            </select>
          </label>
          <label className="field">
            Action type
            <select
              className="field__control"
              value={eventType}
              onChange={(event) => setEventType(event.target.value)}
            >
              {ACTION_OPTIONS.filter(
                (option, index, all) => all.findIndex((entry) => entry.value === option.value) === index,
              ).map((option) => (
                <option key={option.value || 'all'} value={option.value}>
                  {option.label}
                </option>
              ))}
            </select>
          </label>
          <label className="field">
            User
            <select className="field__control" value={actor} onChange={(event) => setActor(event.target.value)}>
              <option value="">All users</option>
              {actors.map((email) => (
                <option key={email} value={email}>
                  {email}
                </option>
              ))}
            </select>
          </label>
          <label className="field">
            Result
            <select className="field__control" value={result} onChange={(event) => setResult(event.target.value)}>
              <option value="">All</option>
              <option value="success">Success</option>
              <option value="failure">Failed</option>
            </select>
          </label>
        </div>
        <div className="form-actions">
          <Button
            onClick={() => {
              setRange('90d');
              setEventType('');
              setActor('');
              setResult('');
            }}
          >
            Reset
          </Button>
          <Button variant="primary" onClick={exportCsv}>
            Export CSV
          </Button>
        </div>
      </section>

      <section className="table-card">
        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Timestamp</th>
                <th>User</th>
                <th>Action Type</th>
                <th>Details</th>
                <th>IP Address</th>
                <th>Result</th>
              </tr>
            </thead>
            <tbody>
              {(listing?.events ?? []).map((event) => (
                <tr key={event.id}>
                  <td>{new Date(event.occurred_at).toLocaleString()}</td>
                  <td>
                    <strong>{event.actor_email ?? '—'}</strong>
                  </td>
                  <td>
                    <Tag>{event.event_type.replaceAll('_', ' ')}</Tag>
                  </td>
                  <td>{event.detail ?? '—'}</td>
                  <td>{event.ip_address ?? '—'}</td>
                  <td>
                    <Tag tone={event.result === 'success' ? 'success' : 'danger'}>
                      {event.result === 'success' ? 'Success' : 'Failed'}
                    </Tag>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </AdminPageFrame>
  );
}
