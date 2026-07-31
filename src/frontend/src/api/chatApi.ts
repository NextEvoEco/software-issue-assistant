import { API_BASE_URL } from '../constants/fileUpload';
import { getAccessToken } from '../lib/authStorage';
import type {
  ConversationRequest,
  ConversationResponse,
  StreamEvent,
} from '../types/conversation';
import { assertNoG05Fields } from '../types/conversation';

function authHeaders(): HeadersInit {
  const token = getAccessToken();
  return {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  };
}

export async function postChat(request: ConversationRequest): Promise<ConversationResponse> {
  const response = await fetch(`${API_BASE_URL}/api/chat`, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(request),
  });
  if (!response.ok) {
    throw new Error('Failed to send conversation request');
  }
  const payload = (await response.json()) as ConversationResponse;
  assertNoG05Fields(payload);
  return payload;
}

export function streamChat(
  request: ConversationRequest,
  handlers: {
    onEvent: (event: StreamEvent) => void;
    onError?: (error: Error) => void;
  },
): () => void {
  const controller = new AbortController();
  void (async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/chat?stream=true`, {
        method: 'POST',
        headers: authHeaders(),
        body: JSON.stringify(request),
        signal: controller.signal,
      });
      if (!response.ok || !response.body) {
        throw new Error('Failed to stream conversation');
      }
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = '';
      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        buffer += decoder.decode(value, { stream: true });
        const parts = buffer.split('\n\n');
        buffer = parts.pop() ?? '';
        for (const part of parts) {
          const line = part.split('\n').find((entry) => entry.startsWith('data: '));
          if (!line) continue;
          const event = JSON.parse(line.slice(6)) as StreamEvent;
          if (event.result) assertNoG05Fields(event.result);
          handlers.onEvent(event);
        }
      }
    } catch (error) {
      if (!controller.signal.aborted) {
        handlers.onError?.(error instanceof Error ? error : new Error('Stream error'));
      }
    }
  })();
  return () => controller.abort();
}
