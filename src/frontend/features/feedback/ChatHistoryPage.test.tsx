import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_USER } from '../../test-support/fakeApi';

describe('Chat History', () => {
  it('shows rating analytics and dimension trends', async () => {
    const api = createFakeApi({
      'GET /api/feedback/analytics': {
        body: {
          average_rating: 8.2,
          rated_count: 2,
          low_score_count: 1,
          new_issues_created: 1,
          dimension_averages: {
            relevance: 8.5,
            accuracy: 8.0,
            completeness: 8.0,
            traceability: 9.0,
            actionability: 8.0,
          },
          tag_counts: { Helpful: 2 },
          weekly_trend: [{ day: '2026-08-29', average: 8.2 }],
          items: [
            {
              id: 'FB-1',
              created_at: '2026-08-29T00:00:00Z',
              actor_name: 'Viewer Lee',
              actor_email: 'viewer.lee@example.com',
              stars: 4,
              rating_10: 8.2,
              tags: ['Helpful'],
              comment: null,
              query: 'Redis timeout after failover',
              answer_summary: 'raise the pool',
              self_eval_status: 'completed',
              self_eval_error: null,
              evaluation: { relevance: 8, accuracy: 8, completeness: 8, traceability: 9, actionability: 8 },
            },
          ],
        },
      },
    });

    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/history']} />);
    expect(await screen.findByRole('heading', { name: 'Chat History' })).toBeInTheDocument();
    expect(screen.getByLabelText('Rating summary')).toHaveTextContent('8.2');
    expect(screen.getByText('Rated chats')).toBeInTheDocument();
    expect(screen.getByText('Low score chats')).toBeInTheDocument();
    expect(screen.getByText('New issues created')).toBeInTheDocument();
    expect(screen.getByText('Helpful 2')).toBeInTheDocument();
    await userEvent.type(screen.getByLabelText('Search chats'), 'Redis');
    expect(screen.getByText('Redis timeout after failover')).toBeInTheDocument();
  });
});
