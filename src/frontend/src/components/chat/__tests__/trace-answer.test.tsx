import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it, vi } from 'vitest';
import { TraceAnswerCard } from '../TraceAnswerCard';
import type { AnswerResponse } from '../../../types/conversation';
import { TRACE_FIELD_ORDER, SECTION_ORDER } from '../../../types/conversation';
import { ClarifyingCard } from '../ClarifyingCard';
import { NoResultsCard } from '../NoResultsCard';

function buildAnswer(answerId?: string | null): AnswerResponse {
  const tree = SECTION_ORDER.map((sectionId) => {
    const fields =
      sectionId === 'RESOLUTION'
        ? ['solution', 'workaround', 'verification', 'affected_version', 'fixed_version']
        : sectionId === 'DETERMINATION · Problem'
          ? [
              'problem_description',
              'observed_symptoms',
              'special_environment',
              'dependencies',
            ]
          : [
              'problem_determination_method',
              'candidate_causes',
              'excluded_causes',
              'confirmed_cause',
            ];
    return {
      id: sectionId,
      fields: fields.map((key) =>
        key === 'solution'
          ? {
              key,
              empty: false,
              entries: [
                {
                  value: 'Clear browser cache',
                  sourceFileName: 'fix.txt',
                  confidence: 0.9,
                  similarity: 0.8,
                  citation: {
                    segmentId: 's1',
                    fileId: 'f1',
                    fileName: 'fix.txt',
                    fieldType: 'solution',
                    excerpt: 'Clear browser cache',
                    locator: { page: 1, line: 1 },
                    confidence: 0.9,
                    similarity: 0.8,
                  },
                },
              ],
            }
          : { key, empty: true, entries: [] },
      ),
    };
  }) as AnswerResponse['tree'];

  return {
    type: 'Software Issue Assistant',
    lowConfidence: false,
    title: 'Software Issue Assistant',
    summary: { solution: 'Clear browser cache', affectedVersion: '2.1' },
    sources: [{ fileId: 'f1', fileName: 'fix.txt' }],
    tree,
    overallConfidence: 0.9,
    answerId,
  };
}

describe('trace answer UI', () => {
  it('renders sources, empty placeholders, and expand/collapse', async () => {
    const user = userEvent.setup();
    const onToggle = vi.fn();
    render(<TraceAnswerCard response={buildAnswer()} expanded onToggle={onToggle} />);
    expect(screen.getAllByText('fix.txt').length).toBeGreaterThan(0);
    expect(screen.getAllByText('No entries found in indexed files').length).toBeGreaterThan(0);
    expect(TRACE_FIELD_ORDER).toHaveLength(13);
    await user.click(screen.getByRole('button', { name: 'Hide full trace' }));
    expect(onToggle).toHaveBeenCalled();
    expect(screen.queryByTestId('rating-panel')).not.toBeInTheDocument();
  });

  it('shows rating panel only when answerId is present', () => {
    render(
      <TraceAnswerCard
        response={buildAnswer('ans-1')}
        expanded={false}
        onToggle={vi.fn()}
        onNewIssue={vi.fn()}
      />,
    );
    expect(screen.getByTestId('rating-panel')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'New Issue' })).toBeInTheDocument();
  });

  it('does not show rating or new issue on clarifying/no-results', () => {
    const { rerender } = render(
      <ClarifyingCard response={{ type: 'clarifying', questions: ['x'], missingFields: [] }} />,
    );
    expect(screen.queryByTestId('rating-panel')).not.toBeInTheDocument();
    expect(screen.queryByText('New Issue')).not.toBeInTheDocument();
    rerender(
      <MemoryRouter>
        <NoResultsCard
          response={{ type: 'no_results', message: 'None', actions: ['upload_files'] }}
          onRephrase={vi.fn()}
        />
      </MemoryRouter>,
    );
    expect(screen.queryByTestId('rating-panel')).not.toBeInTheDocument();
    expect(screen.queryByText('New Issue')).not.toBeInTheDocument();
  });
});
