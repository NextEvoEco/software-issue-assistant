import { render, screen, waitFor } from '@testing-library/react';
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

function coverage(covered = true): CoverageRow[] {
  return Object.entries(CATEGORIES).map(([field_id, category]) => ({
    field_id,
    category,
    covered,
  }));
}

const READY_FILE: StoredFileView = {
  id: 'file-1',
  file_name: 'ISS-20260701-004.md',
  document_type: 'issue',
  content_type: 'text/markdown',
  size_bytes: 1600,
  lifecycle: 'ready',
  parsed_count: 15,
  field_total: 15,
  coverage: coverage(true),
  chunk_count: 15,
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
  chunks: [
    {
      id: 'c1',
      fields: ['problem_description'],
      text: 'cluster failover',
      source_file: 'ISS-20260701-004.md',
      location: 'L1',
      vector_id: 'c1',
    },
  ],
};

describe('File upload', () => {
  it('requires a document type before upload and then shows ready coverage', async () => {
    const api = createFakeApi({
      'POST /api/files': { body: READY_FILE },
    });
    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/upload']} />);

    expect(await screen.findByRole('heading', { name: 'File Upload' })).toBeInTheDocument();
    const file = new File(['problem_description: outage'], 'ISS-20260701-004.md', {
      type: 'text/markdown',
    });
    await userEvent.upload(document.querySelector('input[type="file"]') as HTMLInputElement, file);
    expect(await screen.findByText('Choose one document type before uploading.')).toBeInTheDocument();

    await userEvent.click(screen.getByRole('radio', { name: 'Issue' }));
    await userEvent.upload(document.querySelector('input[type="file"]') as HTMLInputElement, file);

    expect(await screen.findByText('Ready for Search')).toBeInTheDocument();
    expect(screen.getByText('15 / 15 fields parsed')).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Hide fields' }));
    expect(screen.queryByText('problem_description')).not.toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Show fields' }));
    expect(screen.getByText('problem_description')).toBeInTheDocument();
    await waitFor(() => expect(api.calls.some((call) => call.method === 'POST' && call.path === '/api/files')).toBe(true));
  });
});
