import type { FileType } from '../types/files';

export const MAX_UPLOAD_BYTES = 20 * 1024 * 1024;
export const MAX_BATCH_FILES = 5;

export const SUPPORTED_FILE_TYPES: FileType[] = ['PDF', 'DOCX', 'PPTX', 'XLSX', 'TXT', 'MD'];

export const FILE_ACCEPT = '.pdf,.docx,.pptx,.xlsx,.txt,.md';

export const FILE_LIST_PAGE_SIZE = 10;

export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? '';
