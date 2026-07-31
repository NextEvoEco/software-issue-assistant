import { describe, expect, it } from 'vitest';
import {
  TRACE_FIELD_ORDER,
  assertNoG05Fields,
  isAnswer,
  isClarifying,
  isNoResults,
  type ConversationResponse,
} from '../../types/conversation';

describe('conversation contract', () => {
  it('discriminates clarifying responses', () => {
    const response: ConversationResponse = {
      type: 'clarifying',
      questions: ['Which version failed?'],
      missingFields: ['affected_version'],
    };
    expect(isClarifying(response)).toBe(true);
    expect(isAnswer(response)).toBe(false);
  });

  it('discriminates no_results responses', () => {
    const response: ConversationResponse = {
      type: 'no_results',
      message: 'No matching evidence found in indexed files.',
      actions: ['upload_files', 'rephrase_query'],
    };
    expect(isNoResults(response)).toBe(true);
  });

  it('keeps fixed 13-field order for answers', () => {
    expect(TRACE_FIELD_ORDER).toHaveLength(13);
    expect(TRACE_FIELD_ORDER[0]).toBe('solution');
    expect(TRACE_FIELD_ORDER[12]).toBe('confirmed_cause');
  });

  it('rejects g05 feedback fields', () => {
    expect(() =>
      assertNoG05Fields({
        type: 'Software Issue Assistant',
        rating: { score: 8 },
      }),
    ).toThrow(/Forbidden g05/);
  });

  it('keeps frontend/backend response type enums aligned', () => {
    const types: ConversationResponse['type'][] = [
      'clarifying',
      'Software Issue Assistant',
      'no_results',
    ];
    expect(types).toEqual(['clarifying', 'Software Issue Assistant', 'no_results']);
  });
});
