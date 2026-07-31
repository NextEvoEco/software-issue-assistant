import { describe, expect, it } from 'vitest';
import {
  chatReducer,
  createInitialChatState,
  toRequestMessages,
} from '../../../state/chatSession';

describe('chat foundation', () => {
  it('tracks submit and streaming lifecycle in session state', () => {
    let state = createInitialChatState();
    state = chatReducer(state, { type: 'setInput', value: 'Login fails' });
    state = chatReducer(state, { type: 'appendUser', id: 'u1', content: 'Login fails' });
    state = chatReducer(state, { type: 'beginAssistant', id: 'a1' });
    expect(state.streaming).toBe(true);
    state = chatReducer(state, {
      type: 'completeAssistant',
      id: 'a1',
      response: {
        type: 'clarifying',
        questions: ['Which version?'],
        missingFields: ['affected_version'],
      },
    });
    expect(state.streaming).toBe(false);
    expect(toRequestMessages(state.messages)).toHaveLength(2);
  });

  it('defaults lowConfidence answers to collapsed trace', () => {
    let state = createInitialChatState();
    state = chatReducer(state, { type: 'beginAssistant', id: 'a1' });
    state = chatReducer(state, {
      type: 'completeAssistant',
      id: 'a1',
      response: {
        type: 'Software Issue Assistant',
        lowConfidence: true,
        title: 'Software Issue Assistant',
        summary: {},
        sources: [],
        tree: [],
        overallConfidence: 0.2,
      },
    });
    expect(state.expandedTrace.a1).toBe(false);
  });
});
