import { describe, expect, it } from 'vitest';
import {
  isFeedbackEligible,
  validateComment,
  validateIssueDraft,
  validateRating,
  validateTags,
} from '../../../lib/feedbackValidation';
import type { AnswerResponse, ClarifyingResponse, NoResultsResponse } from '../../../types/conversation';
import { emptyIssueFields } from '../../../types/feedback';

const answer = (answerId?: string | null): AnswerResponse => ({
  type: 'Software Issue Assistant',
  lowConfidence: false,
  title: 'Software Issue Assistant',
  summary: {},
  sources: [],
  tree: [],
  overallConfidence: 0.8,
  answerId,
});

describe('feedback-foundation', () => {
  it('validates rating, tags, and comment length', () => {
    expect(validateRating(null)).toMatch(/Select a rating/);
    expect(validateRating(0)).toMatch(/1 to 10/);
    expect(validateRating(11)).toMatch(/1 to 10/);
    expect(validateRating(7)).toBeNull();
    expect(validateTags(['incomplete'])).toBeNull();
    expect(validateTags(['nope'])).toMatch(/Invalid tags/);
    expect(validateComment('ok')).toBeNull();
    expect(validateComment('x'.repeat(501))).toMatch(/500/);
  });

  it('validates issue draft metadata and fields', () => {
    expect(
      validateIssueDraft({
        title: '',
        type: 'bug',
        severity: 'low',
        fields: {},
      }),
    ).toMatch(/Title/);
    expect(
      validateIssueDraft({
        title: 'Login',
        type: 'bug',
        severity: 'high',
        fields: emptyIssueFields(),
      }),
    ).toBeNull();
    expect(
      validateIssueDraft({
        title: 'Login',
        type: 'bug',
        severity: 'high',
        fields: { mystery: 'x' } as never,
      }),
    ).toMatch(/Unknown trace fields/);
  });

  it('limits feedback eligibility to supported answers with answerId', () => {
    const clarifying: ClarifyingResponse = {
      type: 'clarifying',
      questions: ['What version?'],
      missingFields: ['version'],
    };
    const noResults: NoResultsResponse = {
      type: 'no_results',
      message: 'None',
      actions: ['upload_files'],
    };
    expect(isFeedbackEligible(clarifying)).toBe(false);
    expect(isFeedbackEligible(noResults)).toBe(false);
    expect(isFeedbackEligible(answer(null))).toBe(false);
    expect(isFeedbackEligible(answer('ans-1'))).toBe(true);
  });
});
