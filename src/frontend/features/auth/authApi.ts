/** Auth endpoints, reached through the shared API client boundary only. */

import { ApiError, apiClient, type ApiClient } from '@shared/api/client';
import type { AccountLockDetails, SignedInUser } from '@shared/session/sessionContext';

export interface SessionResponse {
  token: string;
  expires_at: string;
  user: SignedInUser;
}

export type AuthFailureReason =
  | 'invalid_credentials'
  | 'account_inactive'
  | 'account_locked'
  | 'session_expired'
  | 'session_invalid'
  | 'not_authenticated';

export function login(
  email: string,
  password: string,
  client: ApiClient = apiClient,
): Promise<SessionResponse> {
  return client.request<SessionResponse>('/auth/login', {
    method: 'POST',
    body: { email, password },
  });
}

export function readSession(client: ApiClient = apiClient): Promise<SignedInUser> {
  return client.request<SignedInUser>('/auth/session');
}

export function logout(client: ApiClient = apiClient): Promise<{ ended: boolean }> {
  return client.request<{ ended: boolean }>('/auth/logout', { method: 'POST' });
}

export function failureReasonOf(error: unknown): AuthFailureReason | null {
  if (!(error instanceof ApiError)) {
    return null;
  }
  const reason = error.envelope.details['reason'];
  return (reason as AuthFailureReason | undefined) ?? null;
}

export function lockDetailsOf(error: unknown): AccountLockDetails | null {
  if (!(error instanceof ApiError) || failureReasonOf(error) !== 'account_locked') {
    return null;
  }
  const {
    email = '',
    locked_at = '',
    failed_attempts = '',
    unlocks_at = '',
  } = error.envelope.details;
  return { email, locked_at, failed_attempts, unlocks_at };
}
