import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_USER } from '../../test-support/fakeApi';

const SETTINGS = {
  user_id: 'user-1',
  email: 'viewer.lee@example.com',
  display_name: 'Viewer Lee',
  locale: 'en',
  theme: 'system',
  has_avatar: false,
  avatar_content_type: null,
};

describe('Personal settings', () => {
  it('shows only the signed-in profile and nine languages', async () => {
    const api = createFakeApi({ 'GET /api/settings': { body: SETTINGS } });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/settings']} />);

    expect(await screen.findByRole('heading', { name: 'Personal Settings' })).toBeInTheDocument();
    expect(screen.getByLabelText('Display name')).toHaveValue('Viewer Lee');
    expect(screen.getByLabelText('Email')).toHaveValue('viewer.lee@example.com');
    expect(screen.getByLabelText('Email')).toHaveAttribute('readOnly');
    expect(screen.getByRole('radiogroup', { name: 'Product language' }).querySelectorAll('[role="radio"]')).toHaveLength(
      9,
    );
    expect(screen.queryByRole('button', { name: 'Add User' })).not.toBeInTheDocument();
  });

  it('marks the form dirty, then saves display name, language, and theme', async () => {
    const api = createFakeApi({
      'GET /api/settings': { body: SETTINGS },
      'PUT /api/settings': {
        body: { ...SETTINGS, display_name: 'Lee', locale: 'ar', theme: 'dark' },
      },
    });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/settings']} />);
    await screen.findByRole('heading', { name: 'Personal Settings' });

    await userEvent.clear(screen.getByLabelText('Display name'));
    await userEvent.type(screen.getByLabelText('Display name'), 'Lee');
    expect(screen.getByText('Unsaved changes')).toBeInTheDocument();

    await userEvent.click(screen.getByRole('radio', { name: /Arabic/ }));
    expect(document.documentElement.dir).toBe('rtl');

    await userEvent.click(screen.getByRole('button', { name: 'Dark' }));
    expect(document.documentElement.dataset['theme']).toBe('dark');

    await userEvent.click(screen.getByRole('button', { name: 'Save changes' }));
    await waitFor(() => expect(screen.getByText('Settings saved successfully.')).toBeInTheDocument());
    const saved = api.calls.find((call) => call.method === 'PUT');
    expect(saved?.body).toMatchObject({ display_name: 'Lee', locale: 'ar', theme: 'dark' });
  });

  it('warns before leaving with unsaved changes', async () => {
    const api = createFakeApi({ 'GET /api/settings': { body: SETTINGS } });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/settings']} />);
    await screen.findByRole('heading', { name: 'Personal Settings' });

    await userEvent.type(screen.getByLabelText('Display name'), ' Jr');
    await userEvent.click(screen.getByRole('link', { name: 'Workspace' }));

    const dialog = screen.getByRole('dialog', { name: 'Unsaved changes' });
    expect(within(dialog).getByRole('button', { name: 'Stay on page' })).toBeInTheDocument();
    expect(within(dialog).getByRole('button', { name: 'Discard changes' })).toBeInTheDocument();
    expect(within(dialog).getByRole('button', { name: 'Save changes' })).toBeInTheDocument();

    await userEvent.click(within(dialog).getByRole('button', { name: 'Stay on page' }));
    expect(screen.getByRole('heading', { name: 'Personal Settings' })).toBeInTheDocument();
  });

  it('rejects an oversized avatar before upload', async () => {
    const api = createFakeApi({ 'GET /api/settings': { body: SETTINGS } });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/settings']} />);
    await screen.findByRole('heading', { name: 'Personal Settings' });

    const file = new File([new Uint8Array(5 * 1024 * 1024 + 1)], 'huge.png', { type: 'image/png' });
    await userEvent.upload(screen.getByLabelText('Avatar file'), file);
    expect(await screen.findByRole('alert')).toHaveTextContent('Maximum file size is 5 MB.');
    expect(api.calls.every((call) => !String(call.path).includes('/avatar'))).toBe(true);
  });

  it('announces a save failure accessibly', async () => {
    const api = createFakeApi({
      'GET /api/settings': { body: SETTINGS },
      'PUT /api/settings': {
        status: 500,
        body: { status: 'processing_failure', message: 'store unavailable', details: {} },
      },
    });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/settings']} />);
    await screen.findByRole('heading', { name: 'Personal Settings' });
    await userEvent.type(screen.getByLabelText('Display name'), ' X');
    await userEvent.click(screen.getByRole('button', { name: 'Save changes' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('store unavailable');
  });
});
