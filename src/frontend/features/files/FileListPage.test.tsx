import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_USER } from '../../test-support/fakeApi';

import type { CoverageRow, StoredFileView } from './filesApi';

const CATEGORIES: Record<string, string> = {
  problem_description: 'Problem Profile',
  observed_symptoms: 'Problem Profile',
  problem_determination_method: 'Problem Profile',
  special_environment: 'Problem Profile',
  dependencies: 'Problem Profile',
  suspected_cause: 'Cause & Scope',
  confirmed_cause: 'Cause & Scope',
  affected_version: 'Cause & Scope',
  impact: 'Cause & Scope',
  missing_information: 'Cause & Scope',
  solution: 'Resolution',
  workaround: 'Resolution',
  verification: 'Resolution',
  fixed_version: 'Resolution',
  decision: 'Resolution',
};

function coverage(filled: string[]): CoverageRow[] {
  const set = new Set(filled);
  return Object.entries(CATEGORIES).map(([field_id, category]) => ({
    field_id,
    category,
    covered: set.has(field_id),
  }));
}

const FILE: StoredFileView = {
  id: 'file-1',
  file_name: 'ISS-20260701-004.md',
  document_type: 'issue',
  content_type: 'text/markdown',
  size_bytes: 1600,
  lifecycle: 'ready',
  parsed_count: 2,
  field_total: 15,
  coverage: coverage(['problem_description', 'solution']),
  chunk_count: 2,
  error_message: null,
  owner_id: 'user-1',
  owner_email: 'viewer.lee@example.com',
  created_at: '2026-08-25T14:20:00Z',
  uploaded_at: '2026-08-25T14:20:00Z',
  parsed_at: '2026-08-25T14:20:01Z',
  indexed_at: '2026-08-25T14:20:02Z',
  deleted_at: null,
  recoverable_until: null,
  cancelled: false,
};

describe('File list', () => {
  it('opens a detail panel and confirms soft delete', async () => {
    let deleted = false;
    const api = createFakeApi({
      'GET /api/files': () => ({
        body: deleted ? { items: [], total: 0 } : { items: [FILE], total: 1 },
      }),
      'POST /api/files/file-1/delete': {
        body: { ...FILE, lifecycle: 'deleted', deleted_at: '2026-08-29T00:00:00Z' },
      },
    });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/files']} />);

    expect(await screen.findByRole('heading', { name: 'File List' })).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'View ISS-20260701-004.md details' }));

    const panel = screen.getByRole('dialog', { name: 'File Details' });
    expect(within(panel).getAllByText('ISS-20260701-004.md').length).toBeGreaterThan(0);
    expect(within(panel).getByText('2 / 15 fields are populated.')).toBeInTheDocument();
    expect(within(panel).getByLabelText('RAG field coverage')).toBeInTheDocument();

    await userEvent.click(within(panel).getByRole('button', { name: 'Delete file' }));
    const confirm = screen.getByRole('dialog', { name: 'Delete this file?' });
    deleted = true;
    await userEvent.click(within(confirm).getByRole('button', { name: 'Delete file' }));
    expect(await screen.findByText('File deleted. It remains recoverable for 30 days.')).toBeInTheDocument();
  });
});
