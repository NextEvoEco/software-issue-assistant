import type { ApiClient } from '@shared/api/client';
import { apiClient } from '@shared/api/client';

export const QUICK_TAGS = [
  'Helpful',
  'Answer accurate',
  'Needs more detail',
  'Sources insufficient',
  'Incomplete',
  'Traceable',
] as const;

export const STAR_OPTIONS = [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5] as const;

export interface FeedbackRecordView {
  id: string;
  created_at: string;
  actor_name: string;
  actor_email: string;
  stars: number;
  rating_10: number;
  tags: string[];
  comment: string | null;
  query: string;
  answer_summary: string;
  self_eval_status: 'completed' | 'failed';
  self_eval_error: string | null;
  evaluation: Record<string, number> | null;
}

export interface ChatAnalytics {
  average_rating: number;
  rated_count: number;
  low_score_count: number;
  new_issues_created: number;
  dimension_averages: Record<string, number>;
  tag_counts: Record<string, number>;
  weekly_trend: { day: string; average: number }[];
  items: FeedbackRecordView[];
}

export interface IssueFieldView {
  field_id: string;
  category: string;
  value: string | null;
  covered: boolean;
}

export interface IssueView {
  id: string;
  created_at: string;
  actor_id: string;
  actor_email: string;
  actor_name: string;
  query: string;
  answer_summary: string;
  linked_evidence: string;
  fields: IssueFieldView[];
  status: string;
  file_id: string | null;
  document_type: string;
  covered_count: number;
  title: string;
}

export interface IssueHistory {
  created_by_me: number;
  team_count: number;
  open_count: number;
  fields_captured: number;
  items: IssueView[];
}

export function submitFeedback(
  payload: {
    stars: number;
    tags: string[];
    comment?: string;
    query: string;
    answer_summary: string;
    field_ids: string[];
  },
  client: ApiClient = apiClient,
): Promise<FeedbackRecordView> {
  return client.request<FeedbackRecordView>('/feedback', { method: 'POST', body: payload });
}

export function loadChatAnalytics(client: ApiClient = apiClient): Promise<ChatAnalytics> {
  return client.request<ChatAnalytics>('/feedback/analytics');
}

export function createIssue(
  payload: {
    query: string;
    answer_summary: string;
    linked_evidence: string;
    fields: Record<string, string | null>;
  },
  client: ApiClient = apiClient,
): Promise<IssueView> {
  return client.request<IssueView>('/feedback/issues', { method: 'POST', body: payload });
}

export function listIssues(
  query: { q?: string; creator?: string; status?: string; min_fields?: number; max_fields?: number } = {},
  client: ApiClient = apiClient,
): Promise<IssueHistory> {
  const params = new URLSearchParams();
  if (query.q) params.set('q', query.q);
  if (query.creator) params.set('creator', query.creator);
  if (query.status) params.set('status', query.status);
  if (query.min_fields != null) params.set('min_fields', String(query.min_fields));
  if (query.max_fields != null) params.set('max_fields', String(query.max_fields));
  const suffix = params.toString() ? `?${params.toString()}` : '';
  return client.request<IssueHistory>(`/feedback/issues${suffix}`);
}

export function statusLabel(status: string): string {
  if (status === 'linked') return 'Linked to issue';
  if (status === 'triaged') return 'Triaged';
  if (status === 'closed') return 'Closed';
  return 'Open';
}
