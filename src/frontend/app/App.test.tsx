import { render, screen, within } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { createFakeApi, SIGNED_IN_ADMIN } from '../test-support/fakeApi';
import { App } from './App';

describe('App shell', () => {
  it('renders the unauthenticated layout without a navigation rail', () => {
    render(<App initialUser={null} initialEntries={['/login']} />);

    expect(screen.getByRole('heading', { name: 'Sign In' })).toBeInTheDocument();
    expect(screen.queryByRole('navigation', { name: 'Primary' })).not.toBeInTheDocument();
    expect(document.querySelector('.centered-shell')).not.toBeNull();
  });

  it('renders the authenticated layout with the navigation rail', () => {
    render(<App initialUser={SIGNED_IN_ADMIN} initialEntries={['/']} />);

    expect(screen.getByRole('heading', { name: 'Problem Trace Search' })).toBeInTheDocument();
    expect(screen.getByRole('navigation', { name: 'Primary' })).toBeInTheDocument();
    expect(document.querySelector('.app-shell')).not.toBeNull();
  });

  it('gives every icon-only rail control an accessible name', () => {
    render(<App initialUser={SIGNED_IN_ADMIN} initialEntries={['/']} />);

    const rail = screen.getByRole('navigation', { name: 'Primary' });
    const links = within(rail).getAllByRole('link');

    expect(links.length).toBeGreaterThan(0);
    for (const link of links) {
      expect(link).toHaveAccessibleName();
    }
  });

  it('applies theme and language scaffolding to the document root', () => {
    render(
      <App
        initialUser={SIGNED_IN_ADMIN}
        initialEntries={['/']}
        initialLocale="ar"
        initialTheme="dark"
      />,
    );

    expect(document.documentElement.dataset['theme']).toBe('dark');
    expect(document.documentElement.dir).toBe('rtl');
    expect(document.documentElement.lang).toBe('ar');
  });

  it('sends a signed-out visitor of a protected route to the login screen', () => {
    render(<App initialUser={null} initialEntries={['/']} />);

    expect(screen.getByRole('heading', { name: 'Sign In' })).toBeInTheDocument();
  });

  it('keeps a signed-in visitor away from the login screen', () => {
    render(<App initialUser={SIGNED_IN_ADMIN} initialEntries={['/login']} />);

    expect(screen.getByRole('heading', { name: 'Problem Trace Search' })).toBeInTheDocument();
  });

  it('shows a restoring state while a stored token is being confirmed', () => {
    window.localStorage.setItem('sia.session-token', 'stored-token');
    const { client } = createFakeApi({});

    render(<App apiClient={client} initialEntries={['/']} />);

    expect(screen.getByRole('status')).toHaveTextContent('Restoring your session');
  });
});
