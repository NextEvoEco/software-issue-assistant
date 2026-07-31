import { useEffect, useReducer, useRef } from 'react';
import { postChat } from '../api/chatApi';
import {
  chatReducer,
  createInitialChatState,
  toRequestMessages,
  type ChatState,
} from '../state/chatSession';

export function useChatSession() {
  const [state, dispatch] = useReducer(chatReducer, undefined, createInitialChatState);
  const abortRef = useRef(false);

  useEffect(() => {
    return () => {
      abortRef.current = true;
    };
  }, []);

  async function submit(query?: string) {
    const text = (query ?? state.input).trim();
    if (!text || state.streaming) return;

    const userId = crypto.randomUUID();
    const assistantId = crypto.randomUUID();
    dispatch({ type: 'appendUser', id: userId, content: text });
    dispatch({ type: 'clearInput' });
    dispatch({ type: 'beginAssistant', id: assistantId });

    const messages = toRequestMessages([
      ...state.messages,
      { id: userId, role: 'user', content: text },
    ]);

    try {
      const response = await postChat({
        query: text,
        messages,
        conversationId: state.conversationId,
      });
      if (abortRef.current) return;
      dispatch({ type: 'completeAssistant', id: assistantId, response });
    } catch (error) {
      if (abortRef.current) return;
      dispatch({
        type: 'failAssistant',
        id: assistantId,
        error: error instanceof Error ? error.message : 'Request failed',
      });
    }
  }

  function cancel() {
    abortRef.current = true;
    dispatch({ type: 'setStreaming', value: false });
    dispatch({ type: 'setError', error: 'Cancelled' });
  }

  function retryLast() {
    const lastUser = [...state.messages].reverse().find((message) => message.role === 'user');
    if (lastUser && lastUser.role === 'user') {
      abortRef.current = false;
      void submit(lastUser.content);
    }
  }

  return {
    state: state as ChatState,
    dispatch,
    submit,
    cancel,
    retryLast,
  };
}
