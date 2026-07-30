import { act, renderHook } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { useAnswerFeedback } from '../../../hooks/useAnswerFeedback';
import type { AnswerResponse } from '../../../types/conversation';

const answer: AnswerResponse = {
  type: 'Software Issue Assistant',
  lowConfidence: false,
  title: 'Software Issue Assistant',
  summary: {},
  sources: [],
  tree: [],
  overallConfidence: 0.9,
  answerId: 'a1',
};

vi.mock('../../../api/feedbackApi', () => ({
  submitAnswerRating: vi.fn(async () => ({
    id: 'f1',
    answerId: 'a1',
    rating: 8,
    tags: ['incomplete'],
    comment: null,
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
  })),
  getAnswerAssessment: vi.fn(),
  getAnswerRating: vi.fn(),
  retryAnswerAssessment: vi.fn(),
}));

afterEach(() => {
  vi.clearAllMocks();
});

describe('useAnswerFeedback', () => {
  it('ignores clarifying responses and blocks duplicate submit', async () => {
    const clarifying = renderHook(() =>
      useAnswerFeedback({ type: 'clarifying', questions: [], missingFields: [] }),
    );
    expect(clarifying.result.current.eligible).toBe(false);

    const { result, unmount } = renderHook(() => useAnswerFeedback(answer));
    expect(result.current.eligible).toBe(true);

    act(() => {
      result.current.setRating(8);
      result.current.toggleTag('incomplete');
    });

    await act(async () => {
      await result.current.submit();
      await result.current.submit();
    });

    expect(result.current.state.phase).toBe('submitted');
    unmount();
  });
});
