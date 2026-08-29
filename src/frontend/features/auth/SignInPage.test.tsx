import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_ADMIN, type FakeRoutes } from '../../test-support/fakeApi';

const LOGIN = 'POST /api/auth/login';

const SUCCESS: FakeRoutes = {
  [LOGIN]: {
    body: {
      token: 'issued-token',
      expires_at: '2026-08-28T22:00:00Z',
      user: SIGNED_IN_ADMIN,
    },
  },
};

function failure(reason: string, details: Record<string, string> = {}): FakeRoutes {
  return {
    [LOGIN]: {
      status: 401,
      body: { status: 'authentication_failure', message: reason, details: { reason, ...details } },
    },
  };
}

function renderSignIn(routes: FakeRoutes) {
  const api = createFakeApi(routes);
  render(<App apiClient={api.client} initialUser={null} initialEntries={['/login']} />);
  return api;
}

async function submit(email = 'wei.chen@example.com', password = 'correct-horse-battery') {
  await userEvent.type(screen.getByLabelText('Email'), email);
  await userEvent.type(screen.getByLabelText('Password'), password);
  await userEvent.click(screen.getByRole('button', { name: 'Sign in' }));
}

describe('Sign in', () => {
  it('shows the fields and actions the design requires', () => {
    renderSignIn(SUCCESS);

    expect(screen.getByRole('heading', { name: 'Sign In' })).toBeInTheDocument();
    expect(screen.getByLabelText('Email')).toBeInTheDocument();
    expect(screen.getByLabelText('Password')).toHaveAttribute('type', 'password');
    expect(screen.getByRole('link', { name: 'Forgot password?' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Sign in' })).toBeInTheDocument();
  });

  it('signs the user into the authenticated area on valid credentials', async () => {
    const api = renderSignIn(SUCCESS);

    await submit();

    await waitFor(() =>
      expect(screen.getByRole('heading', { name: 'Problem Trace Search' })).toBeInTheDocument(),
    );
    expect(api.calls[0]?.body).toEqual({
      email: 'wei.chen@example.com',
      password: 'correct-horse-battery',
    });
    expect(window.localStorage.getItem('sia.session-token')).toBe('issued-token');
  });

  it('shows a failure state and stays on the form for invalid credentials', async () => {
    renderSignIn(failure('invalid_credentials'));

    await submit('wei.chen@example.com', 'wrong');

    expect(await screen.findByRole('alert')).toHaveTextContent('Incorrect email or password.');
    expect(screen.getByRole('heading', { name: 'Sign In' })).toBeInTheDocument();
    expect(window.localStorage.getItem('sia.session-token')).toBeNull();
  });

  it('reports an inactive account distinctly from a wrong password', async () => {
    renderSignIn(failure('account_inactive'));

    await submit();

    expect(await screen.findByRole('alert')).toHaveTextContent('This account is not active');
  });

  it('routes a locked account to the account locked screen with its details', async () => {
    renderSignIn(
      failure('account_locked', {
        email: 'alice@corp.com',
        locked_at: '2026-08-14T14:32:00+00:00',
        failed_attempts: '5',
        unlocks_at: '2026-08-14T14:47:00+00:00',
      }),
    );

    await submit('alice@corp.com', 'wrong');

    expect(await screen.findByRole('heading', { name: 'Account Locked' })).toBeInTheDocument();
    expect(screen.getByText('alice@corp.com')).toBeInTheDocument();
    expect(screen.getByText('5')).toBeInTheDocument();
  });

  it('never puts the typed password into the request URL', async () => {
    const api = renderSignIn(SUCCESS);

    await submit();

    await waitFor(() =>
      expect(api.calls.some((call) => call.path === '/api/auth/login')).toBe(true),
    );
    const loginCall = api.calls.find((call) => call.path === '/api/auth/login');
    expect(loginCall?.path).not.toContain('correct-horse-battery');
  });
});
