import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { beforeEach, describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_ADMIN, type FakeApi } from '../../test-support/fakeApi';

function renderLogout(): FakeApi {
  const api = createFakeApi({ 'POST /api/auth/logout': { body: { ended: true } } });
  render(<App apiClient={api.client} initialUser={SIGNED_IN_ADMIN} initialEntries={['/logout']} />);
  return api;
}

describe('Logout confirmation', () => {
  beforeEach(() => {
    window.localStorage.setItem('sia.session-token', 'issued-token');
  });

  it('presents an accessible confirmation dialog before ending the session', () => {
    renderLogout();

    const dialog = screen.getByRole('dialog');
    expect(dialog).toHaveAttribute('aria-modal', 'true');
    expect(dialog).toHaveAccessibleName('Log out of this workspace?');
    expect(dialog).toHaveAccessibleDescription(/wei\.chen@example\.com/);
    expect(screen.getByRole('button', { name: 'Cancel' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Log out' })).toBeInTheDocument();
  });

  it('moves focus into the dialog when it opens', () => {
    renderLogout();

    expect(screen.getByRole('button', { name: 'Cancel' })).toHaveFocus();
  });

  it('ends the session and returns to the login screen when confirmed', async () => {
    const api = renderLogout();

    await userEvent.click(screen.getByRole('button', { name: 'Log out' }));

    await waitFor(() =>
      expect(screen.getByRole('heading', { name: 'Sign In' })).toBeInTheDocument(),
    );
    expect(api.calls.some((call) => call.path === '/api/auth/logout')).toBe(true);
    expect(window.localStorage.getItem('sia.session-token')).toBeNull();
  });

  it('keeps the current session when cancelled', async () => {
    const api = renderLogout();

    await userEvent.click(screen.getByRole('button', { name: 'Cancel' }));

    expect(api.calls.some((call) => call.path === '/api/auth/logout')).toBe(false);
    expect(window.localStorage.getItem('sia.session-token')).toBe('issued-token');
    expect(screen.queryByRole('heading', { name: 'Sign In' })).not.toBeInTheDocument();
  });

  it('closes on Escape without ending the session', async () => {
    const api = renderLogout();

    await userEvent.keyboard('{Escape}');

    expect(api.calls.some((call) => call.path === '/api/auth/logout')).toBe(false);
    expect(window.localStorage.getItem('sia.session-token')).toBe('issued-token');
  });

  it('traps Tab inside the dialog', async () => {
    renderLogout();
    const cancel = screen.getByRole('button', { name: 'Cancel' });
    const confirm = screen.getByRole('button', { name: 'Log out' });

    await userEvent.tab();
    expect(confirm).toHaveFocus();

    await userEvent.tab();
    expect(cancel).toHaveFocus();
  });

  it('sends the bearer token with the logout request', async () => {
    const api = renderLogout();

    await userEvent.click(screen.getByRole('button', { name: 'Log out' }));

    await waitFor(() => expect(api.calls.some((call) => call.path === '/api/auth/logout')).toBe(true));
    expect(api.calls.find((call) => call.path === '/api/auth/logout')?.authorization).toBe(
      'Bearer issued-token',
    );
  });
});
