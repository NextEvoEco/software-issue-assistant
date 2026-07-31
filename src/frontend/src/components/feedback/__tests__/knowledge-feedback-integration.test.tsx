import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi, beforeEach } from 'vitest';
import { TraceAnswerWithIssue } from '../TraceAnswerWithIssue';
import type { AnswerResponse } from '../../../types/conversation';
import { SECTION_ORDER } from '../../../types/conversation';
import { TRACE_ISSUE_FIELDS } from '../../../constants/feedback';

const submitAnswerRating = vi.fn();
const getAnswerAssessment = vi.fn();
const getIssuePreview = vi.fn();
const createIssue = vi.fn();
const retryAnswerAssessment = vi.fn();
const getAnswerRating = vi.fn();

vi.mock('../../../api/feedbackApi', () => ({
  submitAnswerRating: (...args: unknown[]) => submitAnswerRating(...args),
  getAnswerAssessment: (...args: unknown[]) => getAnswerAssessment(...args),
  getIssuePreview: (...args: unknown[]) => getIssuePreview(...args),
  createIssue: (...args: unknown[]) => createIssue(...args),
  retryAnswerAssessment: (...args: unknown[]) => retryAnswerAssessment(...args),
  getAnswerRating: (...args: unknown[]) => getAnswerRating(...args),
}));

function buildAnswer(): AnswerResponse {
  return {
    type: 'Software Issue Assistant',
    lowConfidence: false,
    title: 'Software Issue Assistant',
    summary: { solution: 'Clear cache' },
    sources: [{ fileId: 'f1', fileName: 'auth.txt' }],
    tree: SECTION_ORDER.map((id) => ({ id, fields: [] })) as AnswerResponse['tree'],
    overallConfidence: 0.9,
    answerId: 'ans-e2e',
  };
}

describe('knowledge feedback integration UI', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    submitAnswerRating.mockResolvedValue({
      id: 'fb1',
      answerId: 'ans-e2e',
      rating: 8,
      tags: ['incomplete'],
      comment: 'thin',
      assessmentStatus: 'pending',
      assessment: {
        status: 'pending',
        overall: null,
        dimensions: {
          relevance: null,
          accuracy: null,
          completeness: null,
          traceability: null,
          actionability: null,
        },
        notes: null,
        error: null,
      },
      createdAt: '2026-07-30T00:00:00Z',
    });
    getAnswerAssessment.mockResolvedValue({
      answerId: 'ans-e2e',
      feedbackId: 'fb1',
      assessmentStatus: 'success',
      assessment: {
        status: 'success',
        overall: 0.7,
        dimensions: {
          relevance: 0.8,
          accuracy: 0.7,
          completeness: 0.6,
          traceability: 0.7,
          actionability: 0.7,
        },
        notes: 'ok',
        error: null,
      },
    });
    getIssuePreview.mockResolvedValue({
      answerId: 'ans-e2e',
      title: 'Login fails',
      type: 'bug',
      severity: 'medium',
      status: 'open',
      source: { fileName: 'auth.txt' },
      fields: Object.fromEntries(TRACE_ISSUE_FIELDS.map((k) => [k, ''])),
      evidence: [{ fileId: 'f1', segmentId: 's1' }],
      query: 'login fails',
      answerSnapshot: {},
    });
    createIssue.mockResolvedValue({
      id: 'ISS-00042',
      answerId: 'ans-e2e',
      title: 'Login fails',
      type: 'bug',
      severity: 'medium',
      status: 'open',
      fields: {},
      evidence: [{ fileId: 'f1' }],
      source: {},
      query: 'login fails',
      createdAt: '2026-07-30T00:00:00Z',
    });
  });

  it('runs feedback then issue create toast flow', async () => {
    const user = userEvent.setup();
    render(
      <TraceAnswerWithIssue response={buildAnswer()} expanded={false} onToggle={vi.fn()} />,
    );

    expect(screen.getByTestId('rating-panel')).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: '8 of 10' }));
    await user.click(screen.getByRole('button', { name: 'Incomplete' }));
    await user.click(screen.getByRole('button', { name: 'Submit Feedback' }));

    await waitFor(() => {
      expect(submitAnswerRating).toHaveBeenCalledTimes(1);
      expect(screen.getByText(/Thanks/i)).toBeInTheDocument();
    });

    await user.click(screen.getByRole('button', { name: 'New Issue' }));
    expect(await screen.findByTestId('new-issue-modal')).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: 'Create Issue' }));
    await waitFor(() => {
      expect(createIssue).toHaveBeenCalledTimes(1);
      expect(screen.getByTestId('issue-toast')).toHaveTextContent('ISS-00042');
    });
  });
});
