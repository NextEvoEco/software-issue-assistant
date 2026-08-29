import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { App } from '@app/App';
import { createFakeApi, SIGNED_IN_USER } from '../../test-support/fakeApi';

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

const CATEGORY: Record<string, string> = {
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

describe('Problem Trace Search', () => {
  it('clarifies a short question, then shows a structured answer and trace', async () => {
    const api = createFakeApi({
      'POST /api/search': () => {
        const last = api.calls.at(-1)?.body as { messages: { content: string }[]; skip_clarification?: boolean };
        if (!last.skip_clarification && last.messages.at(-1)?.content === 'help') {
          return {
            body: {
              state: 'clarifying',
              summary: 'A bit more context will improve retrieval.',
              confidence: 0,
              avg_similarity: 0,
              fields: FIELDS.map((field_id) => ({
                field_id,
                category: CATEGORY[field_id],
                covered: false,
                value: null,
                source_file: null,
                location: null,
                similarity: null,
              })),
              chunks: [],
              clarification: {
                prompt: 'A bit more context will improve retrieval. What did you observe?',
                options: ['Timeouts or 5xx errors', 'Skip clarification'],
              },
            },
          };
        }
        return {
          body: {
            state: 'answering',
            summary: 'solution: raise the pool',
            confidence: 72,
            avg_similarity: 0.81,
            fields: FIELDS.map((field_id) => ({
              field_id,
              category: CATEGORY[field_id],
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
          },
        };
      },
    });

    render(<App apiClient={api.client} initialUser={SIGNED_IN_USER} initialEntries={['/']} />);
    expect(await screen.findByRole('heading', { name: 'Problem Trace Search' })).toBeInTheDocument();

    await userEvent.type(screen.getByLabelText('Support question'), 'help');
    await userEvent.click(screen.getByRole('button', { name: 'Search' }));
    expect(await screen.findByText('Clarification needed')).toBeInTheDocument();
    expect(screen.getByText('Clarifying')).toBeInTheDocument();

    await userEvent.click(screen.getByRole('button', { name: 'Skip clarification' }));
    expect(await screen.findByText(/Confidence 72%/)).toBeInTheDocument();
    expect(screen.getByText('solution')).toBeInTheDocument();
    expect(screen.getByText('observed_symptoms (missing)')).toBeInTheDocument();

    await userEvent.click(screen.getByRole('button', { name: 'Show trace' }));
    expect(screen.getByText(/ISS.md L12/)).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Hide trace' }));
  });
});
