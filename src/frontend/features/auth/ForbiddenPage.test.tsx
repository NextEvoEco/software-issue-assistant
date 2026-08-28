import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { SIGNED_IN_USER } from '../../test-support/fakeApi';

function renderForbidden() {
  render(<App initialUser={SIGNED_IN_USER} initialEntries={['/forbidden']} />);
}

describe('Forbidden screen', () => {
  it('shows the 403 code and both roles', () => {
    renderForbidden();

    expect(screen.getByText('403')).toBeInTheDocument();
    expect(screen.getByText('Required: Admin')).toBeInTheDocument();
    expect(screen.getByText('Current: User')).toBeInTheDocument();
  });

  it('offers a return action and a contact administrator action', () => {
    renderForbidden();

    expect(screen.getByRole('button', { name: 'Go back' })).toBeInTheDocument();
    const contact = screen.getByRole('link', { name: 'Contact admin' });
    expect(contact).toHaveAttribute('href', expect.stringContaining('mailto:'));
  });

  it('explains the restriction in words, not only colour', () => {
    renderForbidden();

    expect(screen.getByText(/This section is restricted to administrators/)).toBeInTheDocument();
  });
});
