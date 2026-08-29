import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_USER } from '../../test-support/fakeApi';

const ISSUE = {
  id: 'ISS-20260825-004',
  created_at: '2026-08-25T14:20:00Z',
  actor_id: 'user-1',
  actor_email: 'viewer.lee@example.com',
  actor_name: 'Viewer Lee',
  query: 'Redis timeout after failover',
  answer_summary: 'raise the pool',
  linked_evidence: 'ISS.md L1',
  fields: [
    {
      field_id: 'problem_description',
      category: 'Problem Profile',
      value: 'Redis timeout after failover',
      covered: true,
    },
    {
      field_id: 'solution',
      category: 'Resolution',
      value: 'raise the pool',
      covered: true,
    },
  ],
  status: 'open',
  file_id: null,
  document_type: 'issue',
  covered_count: 2,
  title: 'Redis timeout after failover',
};

describe('Feedback History', () => {
  it('filters records and opens a detail drawer with field coverage', async () => {
    const api = createFakeApi({
      'GET /api/feedback/issues': {
        body: {
          created_by_me: 1,
          team_count: 1,
          open_count: 1,
          fields_captured: 2,
          items: [ISSUE],
        },
      },
    });

    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/feedback']} />);
    expect(await screen.findByRole('heading', { name: 'Feedback History' })).toBeInTheDocument();
    expect(screen.getByLabelText('Issue summary')).toHaveTextContent('Fields captured');
    await userEvent.click(screen.getByRole('button', { name: 'View feedback ISS-20260825-004' }));
    expect(await screen.findByRole('heading', { name: 'Feedback Details' })).toBeInTheDocument();
    expect(screen.getByText('2 / 15 fields are populated.')).toBeInTheDocument();
    expect(screen.getByText('issue')).toBeInTheDocument();
  });
});
