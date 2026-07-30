import { API_BASE_URL } from '../constants/fileUpload';
import { getAccessToken } from '../lib/authStorage';
import type {
  CreatedIssue,
  FeedbackRecord,
  FeedbackSubmitRequest,
  IssueCreateRequest,
  IssuePreview,
} from '../types/feedback';

function authHeaders(extra?: HeadersInit): HeadersInit {
  const token = getAccessToken();
  return {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...extra,
  };
}

async function parseError(response: Response): Promise<never> {
  let detail = `Request failed (${response.status})`;
  try {
    const body = (await response.json()) as { detail?: string };
    if (typeof body.detail === 'string') detail = body.detail;
  } catch {
    // ignore
  }
  throw new Error(detail);
}

export async function submitAnswerRating(
  answerId: string,
  body: FeedbackSubmitRequest,
): Promise<FeedbackRecord> {
  const response = await fetch(`${API_BASE_URL}/api/answers/${answerId}/rating`, {
    method: 'POST',
    headers: authHeaders(
      body.idempotencyKey ? { 'Idempotency-Key': body.idempotencyKey } : undefined,
    ),
    body: JSON.stringify(body),
  });
  if (!response.ok) await parseError(response);
  return (await response.json()) as FeedbackRecord;
}

export async function getAnswerRating(answerId: string): Promise<FeedbackRecord> {
  const response = await fetch(`${API_BASE_URL}/api/answers/${answerId}/rating`, {
    headers: authHeaders(),
  });
  if (!response.ok) await parseError(response);
  return (await response.json()) as FeedbackRecord;
}

export async function getAnswerAssessment(answerId: string): Promise<{
  answerId: string;
  feedbackId: string;
  assessmentStatus: string;
  assessment: FeedbackRecord['assessment'];
}> {
  const response = await fetch(`${API_BASE_URL}/api/answers/${answerId}/assessment`, {
    headers: authHeaders(),
  });
  if (!response.ok) await parseError(response);
  return response.json();
}

export async function retryAnswerAssessment(answerId: string): Promise<{
  answerId: string;
  feedbackId: string;
  assessmentStatus: string;
  assessment: FeedbackRecord['assessment'];
}> {
  const response = await fetch(`${API_BASE_URL}/api/answers/${answerId}/assessment/retry`, {
    method: 'POST',
    headers: authHeaders(),
  });
  if (!response.ok) await parseError(response);
  return response.json();
}

export async function getIssuePreview(answerId: string): Promise<IssuePreview> {
  const response = await fetch(`${API_BASE_URL}/api/answers/${answerId}/issue-preview`, {
    headers: authHeaders(),
  });
  if (!response.ok) await parseError(response);
  return (await response.json()) as IssuePreview;
}

export async function createIssue(
  answerId: string,
  body: IssueCreateRequest,
): Promise<CreatedIssue> {
  const response = await fetch(`${API_BASE_URL}/api/answers/${answerId}/issues`, {
    method: 'POST',
    headers: authHeaders(
      body.idempotencyKey ? { 'Idempotency-Key': body.idempotencyKey } : undefined,
    ),
    body: JSON.stringify(body),
  });
  if (!response.ok) await parseError(response);
  return (await response.json()) as CreatedIssue;
}
