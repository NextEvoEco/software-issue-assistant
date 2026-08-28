import { useState, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';

import { useSession, type AccountLockDetails } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { TextField } from '@shared/ui/TextField';

export const LOCK_STATE_KEY = 'accountLock';

/** Follows docs/design/login.html: email, password, forgot-password link, sign-in action. */
export function SignInPage() {
  const { signIn } = useSession();
  const navigate = useNavigate();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError(null);
    setSubmitting(true);
    const result = await signIn(email, password);
    setSubmitting(false);

    if (result.kind === 'signed_in') {
      navigate('/', { replace: true });
      return;
    }
    if (result.kind === 'account_locked') {
      // The locked screen needs the lock detail, and it is only present on this
      // response, so it travels with the navigation rather than being re-fetched.
      navigate('/account-locked', {
        replace: true,
        state: { [LOCK_STATE_KEY]: result.lock satisfies AccountLockDetails },
      });
      return;
    }
    setError(result.message);
  }

  return (
    <>
      <h1>Sign In</h1>
      <p className="subtitle">Access Software Issue Assistant with your work account.</p>

      <form onSubmit={onSubmit} noValidate>
        <div className="stack">
          <TextField
            label="Email"
            type="email"
            name="email"
            autoComplete="username"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            required
          />
          <TextField
            label="Password"
            type="password"
            name="password"
            autoComplete="current-password"
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            required
          />
          {error ? <Callout tone="error">{error}</Callout> : null}
        </div>

        <div className="form-actions" style={{ justifyContent: 'space-between' }}>
          <a className="muted" href="mailto:admin@example.com">
            Forgot password?
          </a>
          <Button type="submit" variant="primary" loading={submitting}>
            {submitting ? 'Signing in…' : 'Sign in'}
          </Button>
        </div>
      </form>
    </>
  );
}
