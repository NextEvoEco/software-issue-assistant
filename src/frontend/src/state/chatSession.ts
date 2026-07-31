import type {
  ConversationMessage,
  ConversationResponse,
} from '../types/conversation';

export type ChatMessage =
  | { id: string; role: 'user'; content: string }
  | {
      id: string;
      role: 'assistant';
      content?: string;
      response?: ConversationResponse;
      streaming?: boolean;
      error?: string;
    };

export type ChatState = {
  messages: ChatMessage[];
  input: string;
  streaming: boolean;
  error: string | null;
  conversationId: string;
  expandedTrace: Record<string, boolean>;
};

export type ChatAction =
  | { type: 'setInput'; value: string }
  | { type: 'appendUser'; id: string; content: string }
  | { type: 'beginAssistant'; id: string }
  | { type: 'completeAssistant'; id: string; response: ConversationResponse }
  | { type: 'failAssistant'; id: string; error: string }
  | { type: 'setStreaming'; value: boolean }
  | { type: 'setError'; error: string | null }
  | { type: 'toggleTrace'; id: string; expanded?: boolean }
  | { type: 'clearInput' };

export function createInitialChatState(): ChatState {
  return {
    messages: [],
    input: '',
    streaming: false,
    error: null,
    conversationId: crypto.randomUUID(),
    expandedTrace: {},
  };
}

export function chatReducer(state: ChatState, action: ChatAction): ChatState {
  switch (action.type) {
    case 'setInput':
      return { ...state, input: action.value };
    case 'clearInput':
      return { ...state, input: '' };
    case 'appendUser':
      return {
        ...state,
        messages: [...state.messages, { id: action.id, role: 'user', content: action.content }],
      };
    case 'beginAssistant':
      return {
        ...state,
        streaming: true,
        error: null,
        messages: [
          ...state.messages,
          { id: action.id, role: 'assistant', streaming: true },
        ],
      };
    case 'completeAssistant':
      return {
        ...state,
        streaming: false,
        messages: state.messages.map((message) =>
          message.id === action.id && message.role === 'assistant'
            ? { ...message, streaming: false, response: action.response }
            : message,
        ),
        expandedTrace: {
          ...state.expandedTrace,
          [action.id]:
            action.response.type === 'Software Issue Assistant'
              ? !action.response.lowConfidence
              : false,
        },
      };
    case 'failAssistant':
      return {
        ...state,
        streaming: false,
        error: action.error,
        messages: state.messages.map((message) =>
          message.id === action.id && message.role === 'assistant'
            ? { ...message, streaming: false, error: action.error }
            : message,
        ),
      };
    case 'setStreaming':
      return { ...state, streaming: action.value };
    case 'setError':
      return { ...state, error: action.error };
    case 'toggleTrace':
      return {
        ...state,
        expandedTrace: {
          ...state.expandedTrace,
          [action.id]:
            action.expanded ?? !state.expandedTrace[action.id],
        },
      };
    default:
      return state;
  }
}

export function toRequestMessages(messages: ChatMessage[]): ConversationMessage[] {
  return messages
    .filter((message) => message.role === 'user' || (message.role === 'assistant' && message.response))
    .map((message) => {
      if (message.role === 'user') {
        return { role: 'user' as const, content: message.content };
      }
      const content =
        message.response?.type === 'clarifying'
          ? message.response.questions.join('\n')
          : message.response?.type === 'no_results'
            ? message.response.message
            : message.response?.type === 'Software Issue Assistant'
              ? message.response.summary.solution ?? 'Trace answer'
              : message.content ?? '';
      return { role: 'assistant' as const, content };
    });
}
