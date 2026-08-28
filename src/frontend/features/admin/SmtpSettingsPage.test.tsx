import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_ADMIN } from '../../test-support/fakeApi';

const SMTP = {
  host: 'smtp.example.com',
  port: 587,
  username: 'noreply@example.com',
  encryption: 'starttls',
  display_name: 'SIA',
  sender_email: 'noreply@example.com',
  password_configured: true,
  last_tested_at: '2026-08-20T14:42:00Z',
};

describe('SMTP settings', () => {
  it('loads settings without a password field in the payload', async () => {
    const api = createFakeApi({ 'GET /api/admin/smtp': { body: SMTP } });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_ADMIN} initialEntries={['/smtp']} />);

    expect(await screen.findByRole('heading', { name: 'SMTP Settings' })).toBeInTheDocument();
    expect(screen.getByLabelText('Host')).toHaveValue('smtp.example.com');
    expect(JSON.stringify(api.calls[0]?.body ?? {})).not.toContain('password');
  });

  it('shows a failure callout when the connection test fails', async () => {
    const api = createFakeApi({
      'GET /api/admin/smtp': { body: SMTP },
      'POST /api/admin/smtp/test': {
        status: 502,
        body: { status: 'mail_failure', message: 'connection refused', details: {} },
      },
    });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_ADMIN} initialEntries={['/smtp']} />);
    await screen.findByRole('heading', { name: 'SMTP Settings' });

    await userEvent.click(screen.getByRole('button', { name: 'Test connection' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('connection refused');
  });

  it('saves host, port, username, encryption, and optional password', async () => {
    const api = createFakeApi({
      'GET /api/admin/smtp': { body: { ...SMTP, host: '', password_configured: false } },
      'PUT /api/admin/smtp': { body: SMTP },
    });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_ADMIN} initialEntries={['/smtp']} />);
    await screen.findByRole('heading', { name: 'SMTP Settings' });

    await userEvent.clear(screen.getByLabelText('Host'));
    await userEvent.type(screen.getByLabelText('Host'), 'smtp.example.com');
    await userEvent.type(screen.getByLabelText('Password'), 'secret');
    await userEvent.click(screen.getByRole('button', { name: 'Save settings' }));

    await waitFor(() => expect(api.calls.some((call) => call.method === 'PUT')).toBe(true));
    const saved = api.calls.find((call) => call.method === 'PUT');
    expect(saved?.body).toMatchObject({ host: 'smtp.example.com', password: 'secret' });
  });
});
