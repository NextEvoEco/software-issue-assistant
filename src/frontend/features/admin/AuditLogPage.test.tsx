import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_ADMIN } from '../../test-support/fakeApi';

describe('Audit log', () => {
  it('shows summary cards and the required columns', async () => {
    const api = createFakeApi({
      'GET /api/admin/audit?range=90d': {
        body: {
          events: [
            {
              id: '1',
              occurred_at: '2026-08-20T14:37:45Z',
              event_type: 'login_succeeded',
              result: 'success',
              actor_email: 'alice@corp.com',
              ip_address: '192.168.1.10',
              detail: 'Password verification succeeded',
            },
          ],
          summary: { total: 87, successful: 76, failed: 11, users: 4 },
        },
      },
    });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_ADMIN} initialEntries={['/audit']} />);

    expect(await screen.findByRole('heading', { name: 'Audit Log' })).toBeInTheDocument();
    expect(screen.getByText('Total records')).toBeInTheDocument();
    expect(screen.getByText('87')).toBeInTheDocument();
    expect(screen.getAllByText('alice@corp.com').length).toBeGreaterThan(0);
    expect(screen.getByRole('button', { name: 'Export CSV' })).toBeInTheDocument();
  });
});
