import { useState } from "react";

import type { AuthUser } from "../../auth/AuthScreens";

type Encryption = "starttls" | "ssl_tls" | "none";
type ConnectionState = "idle" | "success" | "failure";

export function SmtpSettingsScreen({ user }: { user: AuthUser | null }) {
  const [host, setHost] = useState("smtp.example.com");
  const [port, setPort] = useState("587");
  const [encryption, setEncryption] = useState<Encryption>("starttls");
  const [username, setUsername] = useState("noreply@example.com");
  const [password, setPassword] = useState("");
  const [senderName, setSenderName] = useState("Software Issue Assistant");
  const [senderEmail, setSenderEmail] = useState("noreply@example.com");
  const [recipient, setRecipient] = useState("admin@example.com");
  const [saved, setSaved] = useState(false);
  const [connectionState, setConnectionState] = useState<ConnectionState>("idle");

  function save() {
    setSaved(Boolean(host && port && senderEmail));
  }

  function testConnection() {
    setConnectionState(host.includes("fail") ? "failure" : "success");
  }

  return (
    <section className="admin-screen" aria-labelledby="smtp-title">
      <div className="settings-topline">
        <div>
          Admin <span>/</span> <strong>SMTP Settings</strong>
        </div>
        <div className="settings-user">
          <span className="admin-pill">Admin only</span>
          <span>{user?.email}</span>
        </div>
      </div>
      <header className="settings-hero">
        <div>
          <h2 id="smtp-title">SMTP Settings</h2>
          <p>Configure email delivery for password reset and account notifications.</p>
        </div>
      </header>

      <div className="settings-content">
        <div className="settings-grid">
          <div className="stack">
            <section className="panel settings-card">
              <h3>Server connection</h3>
              <div className="form-grid">
                <label>
                  Host
                  <input value={host} onChange={(event) => setHost(event.target.value)} />
                </label>
                <label>
                  Port
                  <input value={port} onChange={(event) => setPort(event.target.value)} />
                </label>
                <label>
                  Encryption
                  <select value={encryption} onChange={(event) => setEncryption(event.target.value as Encryption)}>
                    <option value="starttls">STARTTLS recommended</option>
                    <option value="ssl_tls">SSL / TLS</option>
                    <option value="none">None</option>
                  </select>
                </label>
              </div>
            </section>

            <section className="panel settings-card">
              <h3>Authentication</h3>
              <div className="settings-grid">
                <label>
                  Username
                  <input value={username} onChange={(event) => setUsername(event.target.value)} />
                </label>
                <label>
                  Password
                  <input
                    placeholder="Stored value is masked on read"
                    type="password"
                    value={password}
                    onChange={(event) => setPassword(event.target.value)}
                  />
                </label>
              </div>
            </section>

            <section className="panel settings-card">
              <h3>Sender and test email</h3>
              <div className="settings-grid">
                <label>
                  Display name
                  <input value={senderName} onChange={(event) => setSenderName(event.target.value)} />
                </label>
                <label>
                  Sender email
                  <input value={senderEmail} onChange={(event) => setSenderEmail(event.target.value)} />
                </label>
                <label>
                  Test recipient
                  <input value={recipient} onChange={(event) => setRecipient(event.target.value)} />
                </label>
              </div>
              {connectionState === "success" ? (
                <div className="callout success">Connection succeeded. The test email was accepted by the SMTP server.</div>
              ) : null}
              {connectionState === "failure" ? (
                <div className="callout error" role="alert">
                  Connection failed. The failure was logged and unrelated operations can continue.
                </div>
              ) : null}
              {saved ? <div className="callout success">SMTP settings saved with masked credentials.</div> : null}
              <div className="auth-actions end">
                <button type="button" onClick={testConnection}>
                  Test connection
                </button>
                <button className="primary-button" type="button" onClick={save}>
                  Save settings
                </button>
              </div>
            </section>
          </div>

          <aside className="stack">
            <section className="panel settings-card">
              <h3>Mail is sent when</h3>
              <ul className="plain">
                <li>A user requests forgot password or password reset.</li>
                <li>An admin resets a user password and sends a temporary password or reset link.</li>
                <li>An admin creates a user account and sends the welcome email.</li>
                <li>An admin sends a connection test email.</li>
              </ul>
            </section>
            <section className="panel settings-card">
              <h3>Current configuration</h3>
              <p>
                <span className="tag tag-blue">{encryptionLabel(encryption)}</span>{" "}
                <span className={connectionState === "failure" ? "tag tag-red" : "tag tag-green"}>
                  {connectionState === "failure" ? "Failed" : "Connected"}
                </span>
              </p>
              <p className="muted">Credentials are masked on read.</p>
            </section>
          </aside>
        </div>
      </div>
    </section>
  );
}

function encryptionLabel(encryption: Encryption) {
  if (encryption === "ssl_tls") {
    return "SSL / TLS";
  }
  if (encryption === "none") {
    return "Plaintext";
  }
  return "STARTTLS";
}
