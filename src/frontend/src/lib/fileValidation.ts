import { MAX_BATCH_FILES, MAX_UPLOAD_BYTES, SUPPORTED_FILE_TYPES } from '../constants/fileUpload';
import type { FileType } from '../types/files';

export interface FileValidationIssue {
  filename: string;
  message: string;
}

const extensionMap: Record<string, FileType> = {
  pdf: 'PDF',
  docx: 'DOCX',
  pptx: 'PPTX',
  xlsx: 'XLSX',
  txt: 'TXT',
  md: 'MD',
};

export function detectFileType(filename: string): FileType | null {
  const ext = filename.split('.').pop()?.toLowerCase() ?? '';
  return extensionMap[ext] ?? null;
}

export function validateSelectedFiles(files: File[], existingCount = 0): FileValidationIssue[] {
  const issues: FileValidationIssue[] = [];
  if (files.length === 0) {
    issues.push({ filename: '', message: 'Select at least one file.' });
    return issues;
  }
  if (existingCount + files.length > MAX_BATCH_FILES) {
    issues.push({ filename: '', message: `Maximum ${MAX_BATCH_FILES} files allowed.` });
    return issues;
  }

  for (const file of files) {
    const type = detectFileType(file.name);
    if (!type || !SUPPORTED_FILE_TYPES.includes(type)) {
      issues.push({
        filename: file.name,
        message: 'Unsupported format. Allowed: PDF, DOCX, PPTX, XLSX, TXT, MD.',
      });
      continue;
    }
    if (file.size > MAX_UPLOAD_BYTES) {
      issues.push({
        filename: file.name,
        message: 'File exceeds 20 MB limit.',
      });
    }
  }
  return issues;
}

export function formatBytes(size: number): string {
  if (size < 1024) return `${size} B`;
  if (size < 1024 * 1024) return `${(size / 1024).toFixed(1)} KB`;
  return `${(size / (1024 * 1024)).toFixed(1)} MB`;
}
