import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it } from 'vitest';

import { AccountLockedPage } from './AccountLockedPage';
import { LOCK_STATE_KEY } from './SignInPage';

const LOCK = {
  email: 'alice@corp.com',
  locked_at: '2026-08-14T14:32:00+00:00',
  failed_attempts: '5',
  unlocks_at: '2026-08-14T14:47:00+00:00',
};

function renderLocked(state: unknown) {
  render(
    <MemoryRouter initialEntries={[{ pathname: '/account-locked', state }]}>
      <AccountLockedPage />
    </MemoryRouter>,
  );
}

describe('Account locked screen', () => {
  it('shows account, locked time, failure count, and expected unlock time', () => {
    renderLocked({ [LOCK_STATE_KEY]: LOCK });

    expect(screen.getByRole('heading', { name: 'Account Locked' })).toBeInTheDocument();
    expect(screen.getByText('alice@corp.com')).toBeInTheDocument();
    expect(screen.getByText('5')).toBeInTheDocument();
    expect(screen.getByText('Locked at')).toBeInTheDocument();
    expect(screen.getByText('Unlocks at')).toBeInTheDocument();
  });

  it('offers a way back to sign in and a way to contact an administrator', () => {
    renderLocked({ [LOCK_STATE_KEY]: LOCK });

    expect(screen.getByRole('link', { name: 'Back to sign in' })).toHaveAttribute('href', '/login');
    expect(screen.getByRole('link', { name: 'Contact admin' })).toHaveAttribute(
      'href',
      expect.stringContaining('mailto:'),
    );
  });

  it('degrades to Unknown rather than blank when opened without lock detail', () => {
    renderLocked(null);

    expect(screen.getAllByText('Unknown').length).toBeGreaterThan(0);
  });
});
