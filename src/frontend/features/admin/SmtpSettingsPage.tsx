import { useEffect, useState, type FormEvent } from 'react';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Tag } from '@shared/ui/Tag';
import { TextField } from '@shared/ui/TextField';

import { AdminPageFrame } from './AdminPageFrame';
import { readSmtp, saveSmtp, testSmtp, type SmtpSettingsView } from './adminApi';

const EMPTY: SmtpSettingsView = {
  host: '',
  port: 587,
  username: '',
  encryption: 'starttls',
  display_name: '',
  sender_email: '',
  password_configured: false,
  last_tested_at: null,
};

export function SmtpSettingsPage() {
  const { client } = useSession();
  const [form, setForm] = useState(EMPTY);
  const [password, setPassword] = useState('');
  const [testRecipient, setTestRecipient] = useState('');
  const [notice, setNotice] = useState<{ tone: 'success' | 'error' | 'info'; text: string } | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    let cancelled = false;
    void readSmtp(client)
      .then((settings) => {
        if (!cancelled) setForm(settings);
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setNotice({
            tone: 'error',
            text: caught instanceof ApiError ? caught.message : 'Unable to load SMTP settings.',
          });
        }
      });
    return () => {
      cancelled = true;
    };
  }, [client]);

  function patch<K extends keyof SmtpSettingsView>(key: K, value: SmtpSettingsView[K]) {
    setForm((current) => ({ ...current, [key]: value }));
  }

  async function onSave(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    try {
      const saved = await saveSmtp(
        {
          host: form.host,
          port: form.port,
          username: form.username,
          encryption: form.encryption,
          display_name: form.display_name,
          sender_email: form.sender_email,
          ...(password ? { password } : {}),
        },
        client,
      );
      setForm(saved);
      setPassword('');
      setNotice({ tone: 'success', text: 'SMTP settings saved.' });
    } catch (caught) {
      setNotice({
        tone: 'error',
        text: caught instanceof ApiError ? caught.message : 'SMTP settings could not be saved.',
      });
    } finally {
      setBusy(false);
    }
  }

  async function onTest() {
    setBusy(true);
    try {
      const tested = await testSmtp(testRecipient || undefined, client);
      setForm(tested);
      setNotice({
        tone: 'success',
        text: 'Connection succeeded. The test email was accepted by the SMTP server.',
      });
    } catch (caught) {
      setNotice({
        tone: 'error',
        text:
          caught instanceof ApiError
            ? caught.message
            : 'The SMTP connection test failed.',
      });
    } finally {
      setBusy(false);
    }
  }

  return (
    <AdminPageFrame
      crumb="SMTP Settings"
      title="SMTP Settings"
      subtitle="Configure email delivery for password reset and account notifications."
    >
      <form className="grid-2" onSubmit={onSave}>
        <div className="stack">
          <section className="card">
            <h2>Server connection</h2>
            <div className="grid-3">
              <TextField label="Host" value={form.host} onChange={(event) => patch('host', event.target.value)} />
              <TextField
                label="Port"
                type="number"
                value={String(form.port)}
                onChange={(event) => patch('port', Number(event.target.value))}
              />
              <label className="field">
                Encryption
                <select
                  className="field__control"
                  value={form.encryption}
                  onChange={(event) =>
                    patch('encryption', event.target.value as SmtpSettingsView['encryption'])
                  }
                >
                  <option value="starttls">STARTTLS recommended</option>
                  <option value="ssl">SSL / TLS</option>
                  <option value="none">None</option>
                </select>
              </label>
            </div>
          </section>
          <section className="card">
            <h2>Authentication</h2>
            <div className="grid-2">
              <TextField
                label="Username"
                value={form.username}
                onChange={(event) => patch('username', event.target.value)}
              />
              <TextField
                label="Password"
                type="password"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                {...(form.password_configured
                  ? { placeholder: 'unchanged', hint: 'Leave blank to keep the stored password.' }
                  : {})}
              />
            </div>
          </section>
          <section className="card">
            <h2>Sender and test email</h2>
            <div className="grid-2">
              <TextField
                label="Display name"
                value={form.display_name}
                onChange={(event) => patch('display_name', event.target.value)}
              />
              <TextField
                label="Sender email"
                type="email"
                value={form.sender_email}
                onChange={(event) => patch('sender_email', event.target.value)}
              />
              <TextField
                label="Test recipient"
                type="email"
                value={testRecipient}
                onChange={(event) => setTestRecipient(event.target.value)}
              />
            </div>
            {notice ? <Callout tone={notice.tone === 'info' ? 'info' : notice.tone}>{notice.text}</Callout> : null}
            <div className="form-actions">
              <Button type="button" onClick={() => void onTest()} disabled={busy || !form.host}>
                Test connection
              </Button>
              <Button variant="primary" type="submit" loading={busy}>
                Save settings
              </Button>
            </div>
          </section>
        </div>
        <aside className="stack">
          <section className="card">
            <h2>Mail is sent when</h2>
            <ul className="muted">
              <li>A user requests forgot password or password reset.</li>
              <li>An admin resets a user password and sends a temporary password or reset link.</li>
              <li>An admin creates a user account and sends the welcome email.</li>
              <li>An admin sends a connection test email.</li>
            </ul>
          </section>
          <section className="card">
            <h2>Current configuration</h2>
            <p>
              <Tag tone="primary">{form.encryption.toUpperCase()}</Tag>{' '}
              <Tag tone={form.host ? 'success' : 'warning'}>{form.host ? 'Configured' : 'Not configured'}</Tag>
            </p>
            <p className="muted">
              Last test: {form.last_tested_at ? new Date(form.last_tested_at).toLocaleString() : 'Never'}
            </p>
          </section>
        </aside>
      </form>
    </AdminPageFrame>
  );
}
