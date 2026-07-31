import { API_BASE_URL } from '../constants/fileUpload';
import { getAccessToken } from '../lib/authStorage';
import type {
  FileListFilters,
  FileListResponse,
  FileStatusEvent,
  UploadResponse,
} from '../types/files';

function authHeaders(): HeadersInit {
  const token = getAccessToken();
  return token ? { Authorization: `Bearer ${token}` } : {};
}

function buildQuery(filters: FileListFilters & { page: number; limit: number }): string {
  const params = new URLSearchParams();
  params.set('page', String(filters.page));
  params.set('limit', String(filters.limit));
  if (filters.search) params.set('search', filters.search);
  if (filters.fileType) params.set('fileType', filters.fileType);
  if (filters.documentType) params.set('documentType', filters.documentType);
  if (filters.startDate) params.set('startDate', filters.startDate);
  if (filters.endDate) params.set('endDate', filters.endDate);
  return params.toString();
}

export async function listFiles(
  filters: FileListFilters & { page: number; limit: number },
): Promise<FileListResponse> {
  const response = await fetch(`${API_BASE_URL}/api/files?${buildQuery(filters)}`, {
    headers: authHeaders(),
  });
  if (!response.ok) {
    throw new Error('Failed to load files');
  }
  return response.json() as Promise<FileListResponse>;
}

export function uploadFiles(
  files: File[],
  onProgress: (percent: number) => void,
): Promise<UploadResponse> {
  return new Promise((resolve, reject) => {
    const formData = new FormData();
    files.forEach((file) => formData.append('files', file));
    const xhr = new XMLHttpRequest();
    xhr.open('POST', `${API_BASE_URL}/api/files`);
    const token = getAccessToken();
    if (token) xhr.setRequestHeader('Authorization', `Bearer ${token}`);
    xhr.upload.onprogress = (event) => {
      if (event.lengthComputable) {
        onProgress(Math.round((event.loaded / event.total) * 100));
      }
    };
    xhr.onload = () => {
      if (xhr.status >= 200 && xhr.status < 300) {
        resolve(JSON.parse(xhr.responseText) as UploadResponse);
        return;
      }
      try {
        const body = JSON.parse(xhr.responseText) as { detail?: { message?: string; errors?: Array<{ message: string }> } };
        const message =
          body.detail?.errors?.map((error) => error.message).join(' ') ??
          body.detail?.message ??
          'Upload failed';
        reject(new Error(message));
      } catch {
        reject(new Error('Upload failed'));
      }
    };
    xhr.onerror = () => reject(new Error('Upload failed'));
    xhr.send(formData);
  });
}

export function subscribeFileStatus(
  fileId: string,
  onEvent: (event: FileStatusEvent) => void,
  onError?: (error: Error) => void,
): () => void {
  const controller = new AbortController();
  void (async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/files/${fileId}/status`, {
        headers: authHeaders(),
        signal: controller.signal,
      });
      if (!response.ok || !response.body) {
        throw new Error('Failed to subscribe to file status');
      }
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = '';
      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        buffer += decoder.decode(value, { stream: true });
        const chunks = buffer.split('\n\n');
        buffer = chunks.pop() ?? '';
        for (const chunk of chunks) {
          const line = chunk
            .split('\n')
            .find((entry) => entry.startsWith('data: '));
          if (!line) continue;
          onEvent(JSON.parse(line.slice(6)) as FileStatusEvent);
        }
      }
    } catch (error) {
      if (!controller.signal.aborted) {
        onError?.(error instanceof Error ? error : new Error('SSE error'));
      }
    }
  })();
  return () => controller.abort();
}
