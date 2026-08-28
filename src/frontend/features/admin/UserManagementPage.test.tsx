import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_ADMIN, SIGNED_IN_USER } from '../../test-support/fakeApi';

const ACCOUNTS = {
  'GET /api/admin/accounts': {
    body: {
      accounts: [
        {
          id: 'admin-1',
          email: 'wei.chen@example.com',
          display_name: 'Wei Chen',
          role: 'admin',
          status: 'active',
          last_login_at: '2026-08-25T10:30:00Z',
          failed_login_attempts: 0,
          locked_at: null,
          lock_expires_at: null,
        },
        {
          id: 'user-1',
          email: 'alice.wang@example.com',
          display_name: 'Alice Wang',
          role: 'user',
          status: 'inactive',
          last_login_at: null,
          failed_login_attempts: 0,
          locked_at: null,
          lock_expires_at: null,
        },
      ],
      counts: { total: 2, active: 1, inactive: 1, admin: 1 },
    },
  },
  'POST /api/admin/accounts': {
    body: {
      id: 'user-2',
      email: 'new@example.com',
      display_name: 'new',
      role: 'user',
      status: 'active',
      last_login_at: null,
      failed_login_attempts: 0,
      locked_at: null,
      lock_expires_at: null,
      mail_delivered: true,
    },
  },
};

describe('User management', () => {
  it('shows totals, roles, and list fields from the design', async () => {
    const api = createFakeApi(ACCOUNTS);
    render(<App apiClient={api.client} initialUser={SIGNED_IN_ADMIN} initialEntries={['/users']} />);

    expect(await screen.findByRole('heading', { name: 'User Management' })).toBeInTheDocument();
    expect(screen.getByText('Total users')).toBeInTheDocument();
    expect(screen.getByText('2')).toBeInTheDocument();
    expect(screen.getAllByText('wei.chen@example.com').length).toBeGreaterThan(0);
    expect(screen.getAllByText('Inactive').length).toBeGreaterThan(0);
    expect(screen.getByRole('button', { name: 'Add User' })).toBeInTheDocument();
  });

  it('requires confirmation before creating an account', async () => {
    const api = createFakeApi(ACCOUNTS);
    render(<App apiClient={api.client} initialUser={SIGNED_IN_ADMIN} initialEntries={['/users']} />);
    await screen.findByRole('heading', { name: 'User Management' });

    await userEvent.click(screen.getByRole('button', { name: 'Add User' }));
    const dialog = screen.getByRole('dialog', { name: 'Add New User' });
    await userEvent.type(within(dialog).getByLabelText('Email'), 'new@example.com');
    await userEvent.type(within(dialog).getByLabelText('Password'), 'temporary');
    await userEvent.click(within(dialog).getByRole('button', { name: 'Create User' }));

    expect(screen.getByRole('dialog', { name: 'Confirm this change' })).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Confirm' }));

    await waitFor(() => expect(api.calls.some((call) => call.method === 'POST')).toBe(true));
    expect(api.calls.find((call) => call.method === 'POST' && call.path === '/api/admin/accounts')?.body).toMatchObject({
      email: 'new@example.com',
      password: 'temporary',
    });
  });

  it('sends a non-admin visitor to the forbidden screen', async () => {
    render(<App initialUser={SIGNED_IN_USER} initialEntries={['/users']} />);
    expect(await screen.findByText('403')).toBeInTheDocument();
  });

  it('hides admin destinations from a user-role rail', () => {
    render(<App initialUser={SIGNED_IN_USER} initialEntries={['/']} />);
    const rail = screen.getByRole('navigation', { name: 'Primary' });
    expect(within(rail).queryByRole('link', { name: 'Users' })).not.toBeInTheDocument();
    expect(within(rail).queryByRole('link', { name: 'Audit Log' })).not.toBeInTheDocument();
    expect(within(rail).queryByRole('link', { name: 'SMTP' })).not.toBeInTheDocument();
  });
});
