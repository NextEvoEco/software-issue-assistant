/** Admin account, audit, and SMTP endpoints. */

import { apiClient, type ApiClient } from '@shared/api/client';

export type AccountRole = 'admin' | 'user';
export type AccountStatus = 'active' | 'inactive' | 'locked';

export interface ManagedAccount {
  id: string;
  email: string;
  display_name: string;
  role: AccountRole;
  status: AccountStatus;
  last_login_at: string | null;
  failed_login_attempts: number;
  locked_at: string | null;
  lock_expires_at: string | null;
  mail_delivered?: boolean;
  mail_error?: string;
}

export interface AccountListResponse {
  accounts: ManagedAccount[];
  counts: { total: number; active: number; inactive: number; admin: number };
}

export interface AuditEventRow {
  id: string;
  occurred_at: string;
  event_type: string;
  result: 'success' | 'failure';
  actor_email: string | null;
  ip_address: string | null;
  detail: string | null;
}

export interface AuditListResponse {
  events: AuditEventRow[];
  summary: { total: number; successful: number; failed: number; users: number };
}

export interface SmtpSettingsView {
  host: string;
  port: number;
  username: string;
  encryption: 'starttls' | 'ssl' | 'none';
  display_name: string;
  sender_email: string;
  password_configured: boolean;
  last_tested_at: string | null;
}

export function listAccounts(
  filters: { email?: string; role?: AccountRole; status?: AccountStatus } = {},
  client: ApiClient = apiClient,
): Promise<AccountListResponse> {
  const params = new URLSearchParams();
  if (filters.email) params.set('email', filters.email);
  if (filters.role) params.set('role', filters.role);
  if (filters.status) params.set('status', filters.status);
  const query = params.toString();
  return client.request(`/admin/accounts${query ? `?${query}` : ''}`);
}

export function createAccount(
  body: { email: string; password: string; role: AccountRole; display_name?: string },
  client: ApiClient = apiClient,
): Promise<ManagedAccount> {
  return client.request('/admin/accounts', { method: 'POST', body });
}

export function changeRole(
  accountId: string,
  role: AccountRole,
  client: ApiClient = apiClient,
): Promise<ManagedAccount> {
  return client.request(`/admin/accounts/${accountId}/role`, { method: 'PATCH', body: { role } });
}

export function changeStatus(
  accountId: string,
  status: AccountStatus,
  client: ApiClient = apiClient,
): Promise<ManagedAccount> {
  return client.request(`/admin/accounts/${accountId}/status`, {
    method: 'PATCH',
    body: { status },
  });
}

export function unlockAccount(accountId: string, client: ApiClient = apiClient): Promise<ManagedAccount> {
  return client.request(`/admin/accounts/${accountId}/unlock`, { method: 'POST' });
}

export function resetPassword(
  accountId: string,
  password: string,
  client: ApiClient = apiClient,
): Promise<ManagedAccount> {
  return client.request(`/admin/accounts/${accountId}/password-reset`, {
    method: 'POST',
    body: { password },
  });
}

export function listAudit(
  filters: { range?: string; event_type?: string; actor_email?: string; result?: string } = {},
  client: ApiClient = apiClient,
): Promise<AuditListResponse> {
  const params = new URLSearchParams();
  if (filters.range) params.set('range', filters.range);
  if (filters.event_type) params.set('event_type', filters.event_type);
  if (filters.actor_email) params.set('actor_email', filters.actor_email);
  if (filters.result) params.set('result', filters.result);
  const query = params.toString();
  return client.request(`/admin/audit${query ? `?${query}` : ''}`);
}

export function readSmtp(client: ApiClient = apiClient): Promise<SmtpSettingsView> {
  return client.request('/admin/smtp');
}

export function saveSmtp(
  body: Omit<SmtpSettingsView, 'password_configured' | 'last_tested_at'> & { password?: string },
  client: ApiClient = apiClient,
): Promise<SmtpSettingsView> {
  return client.request('/admin/smtp', { method: 'PUT', body });
}

export function testSmtp(
  recipient: string | undefined,
  client: ApiClient = apiClient,
): Promise<SmtpSettingsView> {
  return client.request('/admin/smtp/test', { method: 'POST', body: { recipient } });
}
