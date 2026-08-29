import type { ApiClient } from '@shared/api/client';
import { apiClient } from '@shared/api/client';

export type AnswerState = 'clarifying' | 'answering' | 'low_confidence' | 'no_results';

export interface SearchMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface FieldAnswerView {
  field_id: string;
  category: string;
  covered: boolean;
  value: string | null;
  source_file: string | null;
  location: string | null;
  similarity: number | null;
}

export interface SearchChunkView {
  text: string;
  source_file: string;
  location: string;
  fields: string[];
  similarity: number;
}

export interface SearchResponse {
  state: AnswerState;
  summary: string;
  confidence: number;
  avg_similarity: number;
  fields: FieldAnswerView[];
  chunks: SearchChunkView[];
  clarification?: { prompt: string; options: string[] };
}

export function consult(
  payload: { messages: SearchMessage[]; skip_clarification?: boolean },
  client: ApiClient = apiClient,
): Promise<SearchResponse> {
  return client.request<SearchResponse>('/search', { method: 'POST', body: payload });
}
