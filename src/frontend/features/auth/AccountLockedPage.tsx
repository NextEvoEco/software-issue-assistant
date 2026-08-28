import { Link, useLocation } from 'react-router-dom';

import type { AccountLockDetails } from '@shared/session/sessionContext';

import { LOCK_STATE_KEY } from './SignInPage';

function formatTimestamp(value: string): string {
  if (!value) {
    return 'Unknown';
  }
  const parsed = new Date(value);
  return Number.isNaN(parsed.getTime()) ? value : parsed.toLocaleString();
}

/**
 * Follows docs/design/account_locked.html: account, locked time, failure count,
 * expected unlock time, a return-to-sign-in action, and a contact-administrator action
 * (FR-AUTH-011).
 */
export function AccountLockedPage() {
  const location = useLocation();
  const lock = (location.state as Record<string, AccountLockDetails> | null)?.[LOCK_STATE_KEY];

  return (
    <section className="state-card">
      <h1>Account Locked</h1>
      <p className="muted">
        This account is locked after repeated failed password attempts. Wait until the lock expires
        or contact an administrator.
      </p>

      <dl className="details-list">
        <dt>Account</dt>
        <dd>{lock?.email || 'Unknown'}</dd>
        <dt>Locked at</dt>
        <dd>{formatTimestamp(lock?.locked_at ?? '')}</dd>
        <dt>Failed attempts</dt>
        <dd>{lock?.failed_attempts || 'Unknown'}</dd>
        <dt>Unlocks at</dt>
        <dd>{formatTimestamp(lock?.unlocks_at ?? '')}</dd>
      </dl>

      <div className="dialog__actions">
        <Link className="btn btn--secondary" to="/login">
          Back to sign in
        </Link>
        <a className="btn btn--primary" href="mailto:admin@example.com">
          Contact admin
        </a>
      </div>
    </section>
  );
}
