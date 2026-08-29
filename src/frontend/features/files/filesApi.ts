import type { ApiClient } from '@shared/api/client';
import { apiClient } from '@shared/api/client';

export const DOCUMENT_TYPES = [
  { id: 'ticket', label: 'Ticket' },
  { id: 'log', label: 'Log' },
  { id: 'wiki', label: 'Wiki' },
  { id: 'meeting_notes', label: 'Meeting Notes' },
  { id: 'bug_report', label: 'Bug Report' },
  { id: 'changelog', label: 'Changelog' },
  { id: 'issue', label: 'Issue' },
  { id: 'other', label: 'Other' },
] as const;

export type DocumentTypeId = (typeof DOCUMENT_TYPES)[number]['id'];

export type FileLifecycle =
  | 'pending'
  | 'uploading'
  | 'parsing'
  | 'indexing'
  | 'ready'
  | 'error'
  | 'deleted';

export interface CoverageRow {
  field_id: string;
  category: string;
  covered: boolean;
}

export interface EvidenceChunkView {
  id: string;
  fields: string[];
  text: string;
  source_file: string;
  location: string;
  vector_id: string | null;
}

export interface StoredFileView {
  id: string;
  file_name: string;
  document_type: DocumentTypeId;
  content_type: string;
  size_bytes: number;
  lifecycle: FileLifecycle;
  parsed_count: number;
  field_total: number;
  coverage: CoverageRow[];
  chunk_count: number;
  error_message: string | null;
  owner_id: string;
  owner_email: string;
  created_at: string | null;
  uploaded_at: string | null;
  parsed_at: string | null;
  indexed_at: string | null;
  deleted_at: string | null;
  recoverable_until: string | null;
  cancelled: boolean;
  chunks?: EvidenceChunkView[];
}

export interface FileListResponse {
  items: StoredFileView[];
  total: number;
}

export interface FileListQuery {
  q?: string;
  status?: string;
  document_type?: DocumentTypeId | '';
  min_coverage?: number;
  max_coverage?: number;
}

export function documentTypeLabel(id: DocumentTypeId | string): string {
  return DOCUMENT_TYPES.find((item) => item.id === id)?.label ?? id;
}

export function uploadFile(
  file: File,
  documentType: DocumentTypeId,
  client: ApiClient = apiClient,
  signal?: AbortSignal,
): Promise<StoredFileView> {
  const body = new FormData();
  body.append('file', file);
  body.append('document_type', documentType);
  return client.upload<StoredFileView>('/files', body, signal);
}

export function listFiles(query: FileListQuery = {}, client: ApiClient = apiClient): Promise<FileListResponse> {
  const params = new URLSearchParams();
  if (query.q) params.set('q', query.q);
  if (query.status) params.set('status', query.status);
  if (query.document_type) params.set('document_type', query.document_type);
  if (query.min_coverage !== undefined) params.set('min_coverage', String(query.min_coverage));
  if (query.max_coverage !== undefined) params.set('max_coverage', String(query.max_coverage));
  const suffix = params.size > 0 ? `?${params.toString()}` : '';
  return client.request<FileListResponse>(`/files${suffix}`);
}

export function readFile(fileId: string, client: ApiClient = apiClient): Promise<StoredFileView> {
  return client.request<StoredFileView>(`/files/${fileId}`);
}

export function cancelFile(fileId: string, client: ApiClient = apiClient): Promise<StoredFileView> {
  return client.request<StoredFileView>(`/files/${fileId}/cancel`, { method: 'POST' });
}

export function deleteFile(fileId: string, client: ApiClient = apiClient): Promise<StoredFileView> {
  return client.request<StoredFileView>(`/files/${fileId}/delete`, { method: 'POST' });
}

export function recoverFile(fileId: string, client: ApiClient = apiClient): Promise<StoredFileView> {
  return client.request<StoredFileView>(`/files/${fileId}/recover`, { method: 'POST' });
}
