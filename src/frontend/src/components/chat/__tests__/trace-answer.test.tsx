import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';
import { TraceAnswerCard } from '../TraceAnswerCard';
import type { AnswerResponse } from '../../../types/conversation';
import { TRACE_FIELD_ORDER, SECTION_ORDER } from '../../../types/conversation';

function buildAnswer(lowConfidence = false): AnswerResponse {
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
    lowConfidence,
    title: 'Software Issue Assistant',
    summary: { solution: 'Clear browser cache', affectedVersion: '2.1' },
    sources: [{ fileId: 'f1', fileName: 'fix.txt' }],
    tree,
    overallConfidence: lowConfidence ? 0.2 : 0.9,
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
    expect(screen.queryByText('Submit Feedback')).not.toBeInTheDocument();
    expect(screen.queryByText('New Issue')).not.toBeInTheDocument();
  });

  it('shows low confidence warning', () => {
    render(<TraceAnswerCard response={buildAnswer(true)} expanded={false} onToggle={vi.fn()} />);
    expect(screen.getByRole('status')).toHaveTextContent(/Low confidence/i);
  });
});
