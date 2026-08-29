import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { AppProviders } from '@app/providers/AppProviders';
import { createFakeApi, SIGNED_IN_USER } from '../../test-support/fakeApi';
import { FeedbackPanel } from './FeedbackPanel';
import type { SearchResponse } from '../search/searchApi';

const FIELDS = [
  'problem_description',
  'observed_symptoms',
  'problem_determination_method',
  'special_environment',
  'dependencies',
  'suspected_cause',
  'confirmed_cause',
  'affected_version',
  'impact',
  'missing_information',
  'solution',
  'workaround',
  'verification',
  'fixed_version',
  'decision',
];

const RESULT: SearchResponse = {
  state: 'answering',
  summary: 'raise the pool',
  confidence: 72,
  avg_similarity: 0.81,
  fields: FIELDS.map((field_id) => ({
    field_id,
    category: field_id === 'solution' ? 'Resolution' : 'Problem Profile',
    covered: field_id === 'solution',
    value: field_id === 'solution' ? 'raise the pool' : null,
    source_file: field_id === 'solution' ? 'ISS.md' : null,
    location: field_id === 'solution' ? 'L12' : null,
    similarity: field_id === 'solution' ? 0.81 : null,
  })),
  chunks: [
    {
      text: 'raise the pool',
      source_file: 'ISS.md',
      location: 'L12',
      fields: ['solution'],
      similarity: 0.81,
    },
  ],
};

describe('Answer feedback', () => {
  it('keeps submit disabled until a rating is chosen, then saves a 10-point score', async () => {
    const api = createFakeApi({
      'POST /api/feedback': () => {
        const body = api.calls.at(-1)?.body as { stars: number; tags: string[]; comment?: string };
        return {
          body: {
            id: 'FB-1',
            created_at: '2026-08-29T00:00:00Z',
            actor_name: 'Viewer Lee',
            actor_email: 'viewer.lee@example.com',
            stars: body.stars,
            rating_10: body.stars * 2,
            tags: body.tags,
            comment: body.comment ?? null,
            query: 'checkout 502',
            answer_summary: 'raise the pool',
            self_eval_status: 'completed',
            self_eval_error: null,
            evaluation: {
              relevance: 8,
              accuracy: 8,
              completeness: 7,
              traceability: 9,
              actionability: 8,
            },
          },
        };
      },
    });

    render(
      <AppProviders apiClient={api.client} initialUser={SIGNED_IN_USER}>
        <FeedbackPanel result={RESULT} query="checkout 502" />
      </AppProviders>,
    );

    expect(screen.getByRole('button', { name: 'Submit Feedback' })).toBeDisabled();
    await userEvent.click(screen.getByRole('button', { name: '4.5 stars' }));
    await userEvent.click(screen.getByRole('button', { name: 'Helpful' }));
    await userEvent.type(screen.getByLabelText('Comment (optional)'), 'Need version notes');
    await userEvent.click(screen.getByRole('button', { name: 'Submit Feedback' }));
    expect(await screen.findByText(/Saved as 9.0 \/ 10/)).toBeInTheDocument();
    expect(screen.getByText(/traceability 9/)).toBeInTheDocument();
  });
});
