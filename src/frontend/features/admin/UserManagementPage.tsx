import { useEffect, useState } from 'react';

import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Dialog } from '@shared/ui/Dialog';
import { Tag } from '@shared/ui/Tag';
import { TextField } from '@shared/ui/TextField';
import { useSession } from '@shared/session/sessionContext';
import { ApiError } from '@shared/api/client';

import { AdminPageFrame } from './AdminPageFrame';
import {
  changeRole,
  changeStatus,
  createAccount,
  listAccounts,
  resetPassword,
  unlockAccount,
  type AccountListResponse,
  type AccountRole,
  type AccountStatus,
  type ManagedAccount,
} from './adminApi';

type ConfirmKind = 'create' | 'role' | 'status' | 'unlock' | 'password';

function statusTone(status: AccountStatus): 'success' | 'danger' | 'warning' {
  if (status === 'active') return 'success';
  if (status === 'locked') return 'warning';
  return 'danger';
}

function formatWhen(value: string | null): string {
  if (!value) return 'Never';
  const parsed = new Date(value);
  return Number.isNaN(parsed.getTime()) ? value : parsed.toLocaleString();
}

export function UserManagementPage() {
  const { client } = useSession();
  const [listing, setListing] = useState<AccountListResponse | null>(null);
  const [email, setEmail] = useState('');
  const [roleFilter, setRoleFilter] = useState<AccountRole | ''>('');
  const [statusFilter, setStatusFilter] = useState<AccountStatus | ''>('');
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [createOpen, setCreateOpen] = useState(false);
  const [editTarget, setEditTarget] = useState<ManagedAccount | null>(null);
  const [refresh, setRefresh] = useState(0);
  const [pending, setPending] = useState<{
    kind: ConfirmKind;
    summary: string;
    run: () => Promise<void>;
  } | null>(null);

  useEffect(() => {
    let cancelled = false;
    void listAccounts(
      {
        ...(email ? { email } : {}),
        ...(roleFilter ? { role: roleFilter } : {}),
        ...(statusFilter ? { status: statusFilter } : {}),
      },
      client,
    )
      .then((data) => {
        if (!cancelled) setListing(data);
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setError(caught instanceof ApiError ? caught.message : 'Unable to load accounts.');
        }
      });
    return () => {
      cancelled = true;
    };
  }, [client, email, roleFilter, statusFilter, refresh]);

  async function runChange(kind: ConfirmKind, summary: string, action: () => Promise<ManagedAccount>) {
    setPending({
      kind,
      summary,
      run: async () => {
        const result = await action();
        setNotice(
          result.mail_delivered === false
            ? `${summary} Mail was not delivered: ${result.mail_error ?? 'SMTP failed'}.`
            : summary,
        );
        setCreateOpen(false);
        setEditTarget(null);
        setPending(null);
        setRefresh((value) => value + 1);
      },
    });
  }

  return (
    <AdminPageFrame
      crumb="User Management"
      title="User Management"
      subtitle="Create and manage user accounts, assign roles, and monitor account status."
      actions={
        <Button variant="primary" onClick={() => setCreateOpen(true)}>
          Add User
        </Button>
      }
    >
      {error ? <Callout tone="error">{error}</Callout> : null}
      {notice ? <Callout tone="success">{notice}</Callout> : null}

      <section className="stat-grid" aria-label="Account totals">
        <Stat label="Total users" value={listing?.counts.total ?? '—'} />
        <Stat label="Active" value={listing?.counts.active ?? '—'} tone="success" />
        <Stat label="Inactive" value={listing?.counts.inactive ?? '—'} tone="danger" />
        <Stat label="Admin" value={listing?.counts.admin ?? '—'} />
      </section>

      <RoleSummary />

      <section className="panel">
        <div className="form-grid">
          <TextField label="Email" value={email} onChange={(event) => setEmail(event.target.value)} />
          <label className="field">
            Role
            <select
              className="field__control"
              value={roleFilter}
              onChange={(event) => setRoleFilter(event.target.value as AccountRole | '')}
            >
              <option value="">All</option>
              <option value="admin">Admin</option>
              <option value="user">User</option>
            </select>
          </label>
          <label className="field">
            Status
            <select
              className="field__control"
              value={statusFilter}
              onChange={(event) => setStatusFilter(event.target.value as AccountStatus | '')}
            >
              <option value="">All</option>
              <option value="active">Active</option>
              <option value="inactive">Inactive</option>
              <option value="locked">Locked</option>
            </select>
          </label>
        </div>
      </section>

      <section className="table-card">
        <table>
          <thead>
            <tr>
              <th>Email</th>
              <th>Role</th>
              <th>Status</th>
              <th>Last Login</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {(listing?.accounts ?? []).map((account) => (
              <tr key={account.id}>
                <td>
                  <strong>{account.email}</strong>
                </td>
                <td>{account.role === 'admin' ? 'Admin' : 'User'}</td>
                <td>
                  <Tag tone={statusTone(account.status)}>
                    {account.status.charAt(0).toUpperCase() + account.status.slice(1)}
                  </Tag>
                </td>
                <td>{formatWhen(account.last_login_at)}</td>
                <td>
                  <Button onClick={() => setEditTarget(account)}>Edit</Button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      {createOpen ? (
        <CreateUserDialog
          onDismiss={() => setCreateOpen(false)}
          onSubmit={(payload) =>
            void runChange('create', `Created ${payload.email}.`, () => createAccount(payload, client))
          }
        />
      ) : null}

      {editTarget ? (
        <EditUserDialog
          account={editTarget}
          onDismiss={() => setEditTarget(null)}
          onRole={(role) =>
            void runChange('role', `Role for ${editTarget.email} will become ${role}.`, () =>
              changeRole(editTarget.id, role, client),
            )
          }
          onStatus={(status) =>
            void runChange('status', `Status for ${editTarget.email} will become ${status}.`, () =>
              changeStatus(editTarget.id, status, client),
            )
          }
          onUnlock={() =>
            void runChange('unlock', `Unlock ${editTarget.email}.`, () => unlockAccount(editTarget.id, client))
          }
          onReset={(password) =>
            void runChange('password', `Reset password for ${editTarget.email}.`, () =>
              resetPassword(editTarget.id, password, client),
            )
          }
        />
      ) : null}

      {pending ? (
        <Dialog
          title="Confirm this change"
          description={pending.summary}
          onDismiss={() => setPending(null)}
          actions={
            <>
              <Button onClick={() => setPending(null)}>Cancel</Button>
              <Button
                variant="primary"
                onClick={() => {
                  void pending.run().catch((caught: unknown) => {
                    setError(caught instanceof ApiError ? caught.message : 'The change could not be saved.');
                    setPending(null);
                  });
                }}
              >
                Confirm
              </Button>
            </>
          }
        />
      ) : null}
    </AdminPageFrame>
  );
}

function Stat({
  label,
  value,
  tone,
}: {
  label: string;
  value: number | string;
  tone?: 'success' | 'danger';
}) {
  return (
    <div className="stat">
      <div className="stat__label">{label}</div>
      <div className={`stat__value${tone ? ` stat__value--${tone}` : ''}`}>{value}</div>
    </div>
  );
}

function RoleSummary() {
  return (
    <section className="panel" aria-labelledby="roleSummaryTitle">
      <h2 id="roleSummaryTitle">Role permissions</h2>
      <div className="grid-2">
        <div className="card" role="group" aria-label="Admin permissions">
          <h2>Admin</h2>
          <p className="muted">Administrative account. A user can be Admin or User, never both.</p>
          <div className="stack" style={{ marginTop: 12 }}>
            <Tag tone="success">✓ Manage users</Tag>
            <Tag tone="success">✓ Change roles</Tag>
            <Tag tone="success">✓ View audit log</Tag>
            <Tag tone="success">✓ Upload and search documents</Tag>
          </div>
        </div>
        <div className="card" role="group" aria-label="User permissions">
          <h2>User</h2>
          <p className="muted">Standard account. User access excludes administrative controls.</p>
          <div className="stack" style={{ marginTop: 12 }}>
            <Tag tone="danger">✕ Manage users</Tag>
            <Tag tone="danger">✕ Change roles</Tag>
            <Tag tone="danger">✕ View audit log</Tag>
            <Tag tone="success">✓ Upload and search documents</Tag>
          </div>
        </div>
      </div>
      <p className="muted" style={{ margin: '14px 0 0' }}>
        Role controls use a single-select field so one account cannot hold both roles.
      </p>
    </section>
  );
}

function CreateUserDialog({
  onDismiss,
  onSubmit,
}: {
  onDismiss: () => void;
  onSubmit: (payload: { email: string; password: string; role: AccountRole }) => void;
}) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [role, setRole] = useState<AccountRole>('user');

  return (
    <Dialog
      title="Add New User"
      onDismiss={onDismiss}
      actions={
        <>
          <Button onClick={onDismiss}>Cancel</Button>
          <Button
            variant="primary"
            onClick={() => onSubmit({ email, password, role })}
            disabled={!email || !password}
          >
            Create User
          </Button>
        </>
      }
    >
      <div className="stack">
        <TextField label="Email" type="email" value={email} onChange={(event) => setEmail(event.target.value)} />
        <label className="field">
          Role
          <select
            className="field__control"
            value={role}
            onChange={(event) => setRole(event.target.value as AccountRole)}
          >
            <option value="admin">Admin</option>
            <option value="user">User</option>
          </select>
        </label>
        <TextField
          label="Password"
          type="password"
          value={password}
          onChange={(event) => setPassword(event.target.value)}
        />
      </div>
    </Dialog>
  );
}

function EditUserDialog({
  account,
  onDismiss,
  onRole,
  onStatus,
  onUnlock,
  onReset,
}: {
  account: ManagedAccount;
  onDismiss: () => void;
  onRole: (role: AccountRole) => void;
  onStatus: (status: AccountStatus) => void;
  onUnlock: () => void;
  onReset: (password: string) => void;
}) {
  const [role, setRole] = useState(account.role);
  const [password, setPassword] = useState('');
  const nextStatus: AccountStatus = account.status === 'active' ? 'inactive' : 'active';

  return (
    <Dialog
      title={`Edit ${account.email}`}
      onDismiss={onDismiss}
      actions={<Button onClick={onDismiss}>Close</Button>}
    >
      <div className="stack">
        <label className="field">
          Role
          <select
            className="field__control"
            value={role}
            onChange={(event) => setRole(event.target.value as AccountRole)}
          >
            <option value="admin">Admin</option>
            <option value="user">User</option>
          </select>
        </label>
        <Button onClick={() => onRole(role)} disabled={role === account.role}>
          Change role
        </Button>
        {account.status === 'locked' ? (
          <Button onClick={onUnlock}>Unlock account</Button>
        ) : (
          <Button variant={nextStatus === 'inactive' ? 'danger' : 'secondary'} onClick={() => onStatus(nextStatus)}>
            {nextStatus === 'inactive' ? 'Deactivate' : 'Activate'}
          </Button>
        )}
        <TextField
          label="New password"
          type="password"
          value={password}
          onChange={(event) => setPassword(event.target.value)}
        />
        <Button onClick={() => onReset(password)} disabled={!password}>
          Reset password
        </Button>
      </div>
    </Dialog>
  );
}
