import { render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { useSession } from '@shared/session/sessionContext';

import { createFakeApi, SIGNED_IN_ADMIN } from '../../test-support/fakeApi';
import { SessionProvider } from './SessionProvider';

function SessionProbe() {
  const { status, user } = useSession();
  return (
    <div>
      <output data-testid="status">{status}</output>
      <output data-testid="email">{user?.email ?? 'none'}</output>
    </div>
  );
}

describe('SessionProvider', () => {
  it('starts signed out when no token is stored', () => {
    const { client } = createFakeApi({});

    render(
      <SessionProvider client={client}>
        <SessionProbe />
      </SessionProvider>,
    );

    expect(screen.getByTestId('status')).toHaveTextContent('signed_out');
  });

  it('confirms a stored token against the backend before trusting it', async () => {
    window.localStorage.setItem('sia.session-token', 'stored-token');
    const api = createFakeApi({ 'GET /api/auth/session': { body: SIGNED_IN_ADMIN } });

    render(
      <SessionProvider client={api.client}>
        <SessionProbe />
      </SessionProvider>,
    );

    expect(screen.getByTestId('status')).toHaveTextContent('loading');
    await waitFor(() => expect(screen.getByTestId('status')).toHaveTextContent('signed_in'));
    expect(screen.getByTestId('email')).toHaveTextContent('wei.chen@example.com');
    expect(api.calls[0]?.authorization).toBe('Bearer stored-token');
  });

  it('discards a stored token the backend rejects', async () => {
    window.localStorage.setItem('sia.session-token', 'expired-token');
    const { client } = createFakeApi({
      'GET /api/auth/session': {
        status: 401,
        body: {
          status: 'authentication_failure',
          message: 'session_expired',
          details: { reason: 'session_expired' },
        },
      },
    });

    render(
      <SessionProvider client={client}>
        <SessionProbe />
      </SessionProvider>,
    );

    await waitFor(() => expect(screen.getByTestId('status')).toHaveTextContent('signed_out'));
    expect(window.localStorage.getItem('sia.session-token')).toBeNull();
  });
});
