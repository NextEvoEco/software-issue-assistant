export type FileStage = 'upload' | 'parsing' | 'indexing' | 'ready' | 'error';

export type FileType = 'PDF' | 'DOCX' | 'PPTX' | 'XLSX' | 'TXT' | 'MD';

export interface UploadedFileSummary {
  id: string;
  name: string;
  mime: string;
  size: number;
  uploadedAt: string;
  type: FileType;
  documentType?: string | null;
  stage: FileStage;
  parsedFields: string[];
}

export interface FileListResponse {
  files: UploadedFileSummary[];
  total: number;
  page: number;
  limit: number;
}

export interface UploadItemResponse {
  id: string;
  name: string;
  size: number;
  uploadedAt: string;
}

export interface UploadResponse {
  uploads: UploadItemResponse[];
}

export interface FileStatusEvent {
  id: string;
  stage: FileStage;
  progress: number;
  parsedFields: string[];
  error?: string;
}

export interface FileSegment {
  id: string;
  fileId: string;
  content: string;
  fieldType: string;
  location: { page: number | null; line: number | null };
  uploadedAt: string;
}

export interface QueueItem {
  localId: string;
  file?: File;
  id?: string;
  name: string;
  size: number;
  type: FileType;
  stage: FileStage;
  progress: number;
  parsedFields: string[];
  error?: string;
}

export interface FileListFilters {
  search?: string;
  fileType?: FileType;
  documentType?: string;
  startDate?: string;
  endDate?: string;
}
