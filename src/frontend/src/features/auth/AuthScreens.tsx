import { useState } from "react";

export type AuthUser = {
  id: string;
  email: string;
  role: "admin" | "user";
};

type LockedDetails = {
  email: string;
  lockedAt: string;
  failedAttempts: number;
  unlocksAt: string;
};

type LoginResult =
  | { state: "authenticated"; user: AuthUser }
  | { state: "locked"; details: LockedDetails }
  | { state: "inactive" }
  | { state: "invalid" };

type LoginScreenProps = {
  onLogin: (user: AuthUser) => void;
  onLocked: (details: LockedDetails) => void;
};

export function LoginScreen({ onLogin, onLocked }: LoginScreenProps) {
  const [email, setEmail] = useState("wei.chen@example.com");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [emailError, setEmailError] = useState("");
  const [passwordError, setPasswordError] = useState("");

  function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const nextEmailError = email.trim() ? "" : "Email is required.";
    const nextPasswordError = password ? "" : "Password is required.";
    setEmailError(nextEmailError);
    setPasswordError(nextPasswordError);
    if (nextEmailError || nextPasswordError) {
      setError("");
      return;
    }
    const result = authenticateForShell(email, password);

    if (result.state === "authenticated") {
      setError("");
      onLogin(result.user);
      return;
    }
    if (result.state === "locked") {
      setError("");
      onLocked(result.details);
      return;
    }
    setError(result.state === "inactive" ? "This account is inactive." : "Invalid credentials.");
  }

  return (
    <section className="auth-grid" aria-labelledby="login-title">
      <form aria-label="Sign in form" className="panel auth-card" onSubmit={submit}>
        <h2 id="login-title">Welcome back</h2>
        <label>
          Email
          <input
            autoComplete="email"
            type="email"
            className={emailError ? "field-error" : undefined}
            aria-invalid={Boolean(emailError)}
            aria-describedby={emailError ? "login-email-error" : undefined}
            value={email}
            onChange={(event) => {
              setEmail(event.target.value);
              if (emailError) {
                setEmailError("");
              }
            }}
          />
        </label>
        {emailError ? (
          <span className="helper err" id="login-email-error">
            {emailError}
          </span>
        ) : null}
        <label>
          Password
          <input
            autoComplete="current-password"
            type="password"
            className={passwordError ? "field-error" : undefined}
            aria-invalid={Boolean(passwordError)}
            aria-describedby={passwordError ? "login-password-error" : undefined}
            value={password}
            onChange={(event) => {
              setPassword(event.target.value);
              if (passwordError) {
                setPasswordError("");
              }
            }}
          />
        </label>
        {passwordError ? (
          <span className="helper err" id="login-password-error">
            {passwordError}
          </span>
        ) : null}
        {error ? (
          <div className="callout error" role="alert">
            {error}
          </div>
        ) : null}
        <div className="auth-actions">
          <a className="muted-link" href="#forgot-password">
            Forgot password?
          </a>
          <button className="primary-button" type="submit">
            Sign in
          </button>
        </div>
      </form>

      <section className="panel auth-card" aria-label="Account states">
        <h2>Account states</h2>
        <div className="stack">
          <div className="callout">Password reset email can be sent through SMTP.</div>
          <div className="callout error">Account locks after repeated failed attempts.</div>
          <div className="callout warn">Unused sessions expire after a period of inactivity.</div>
          <div className="callout success">
            Active users can access the authenticated application after sign-in.
          </div>
          <div className="stack" aria-label="Loading preview">
            <span className="skeleton" />
            <span className="skeleton" />
          </div>
        </div>
      </section>
    </section>
  );
}

export function LogoutConfirmation({
  user,
  onCancel,
  onConfirm,
}: {
  user: AuthUser;
  onCancel: () => void;
  onConfirm: () => void;
}) {
  return (
    <section
      className="dialog"
      role="dialog"
      aria-labelledby="logout-title"
      aria-describedby="logout-body"
    >
      <h2 id="logout-title">Log out of this workspace?</h2>
      <p id="logout-body" className="muted">
        The active session for {user.email} will end immediately.
      </p>
      <div className="callout">
        Any unsaved form changes or in-progress uploads may be lost. You will need to sign in again
        to continue.
      </div>
      <div className="auth-actions end">
        <button type="button" onClick={onCancel}>
          Cancel
        </button>
        <button className="primary-button" type="button" onClick={onConfirm}>
          Log out
        </button>
      </div>
    </section>
  );
}

export function AccountLockedScreen({
  details,
  onBack,
}: {
  details: LockedDetails;
  onBack: () => void;
}) {
  return (
    <section className="panel locked-card" aria-labelledby="locked-title">
      <div className="locked-icon" aria-hidden="true">
        !
      </div>
      <h2 id="locked-title">Account temporarily locked</h2>
      <p className="muted">
        This account is locked after repeated failed password attempts. Wait until the lock expires
        or contact an administrator.
      </p>
      <dl className="locked-details">
        <dt>Account</dt>
        <dd>{details.email}</dd>
        <dt>Locked at</dt>
        <dd>{details.lockedAt}</dd>
        <dt>Failed attempts</dt>
        <dd>{details.failedAttempts}</dd>
        <dt>Unlocks at</dt>
        <dd>{details.unlocksAt}</dd>
      </dl>
      <div className="auth-actions center">
        <button type="button" onClick={onBack}>
          Back to sign in
        </button>
        <a className="primary-link" href="mailto:admin@example.com">
          Contact admin
        </a>
      </div>
    </section>
  );
}

function authenticateForShell(email: string, password: string): LoginResult {
  const normalizedEmail = email.trim().toLowerCase();
  if (normalizedEmail === "locked@example.com") {
    return {
      state: "locked",
      details: {
        email: normalizedEmail,
        lockedAt: "2026-09-02 12:15",
        failedAttempts: 5,
        unlocksAt: "2026-09-02 12:30",
      },
    };
  }
  if (normalizedEmail === "inactive@example.com") {
    return { state: "inactive" };
  }
  if (normalizedEmail === "wei.chen@example.com" && password === "password") {
    return {
      state: "authenticated",
      user: { id: "admin-1", email: normalizedEmail, role: "admin" },
    };
  }
  if (normalizedEmail === "viewer.lee@example.com" && password === "password") {
    return {
      state: "authenticated",
      user: { id: "user-2", email: normalizedEmail, role: "user" },
    };
  }
  return { state: "invalid" };
}
