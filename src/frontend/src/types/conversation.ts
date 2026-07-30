/** Issue Trace conversation contracts shared with backend schemas. */

export const RESOLUTION_FIELDS = [
  'solution',
  'workaround',
  'verification',
  'affected_version',
  'fixed_version',
] as const;

export const PROBLEM_FIELDS = [
  'problem_description',
  'observed_symptoms',
  'special_environment',
  'dependencies',
] as const;

export const DIAGNOSIS_FIELDS = [
  'problem_determination_method',
  'candidate_causes',
  'excluded_causes',
  'confirmed_cause',
] as const;

export const TRACE_FIELD_ORDER = [
  ...RESOLUTION_FIELDS,
  ...PROBLEM_FIELDS,
  ...DIAGNOSIS_FIELDS,
] as const;

export const SECTION_ORDER = [
  'RESOLUTION',
  'DETERMINATION · Problem',
  'DETERMINATION · Diagnosis',
] as const;

export type TraceFieldKey = (typeof TRACE_FIELD_ORDER)[number];
export type TraceSectionId = (typeof SECTION_ORDER)[number];

export type ResponseType = 'clarifying' | 'Software Issue Assistant' | 'no_results';
export type StreamEventType = 'status' | 'delta' | 'result' | 'error' | 'cancelled' | 'done';
export type ConversationRole = 'user' | 'assistant';

export interface EvidenceLocator {
  page?: number | null;
  line?: number | null;
}

export interface Citation {
  segmentId: string;
  fileId: string;
  fileName: string;
  fieldType: string;
  excerpt: string;
  locator: EvidenceLocator;
  confidence: number;
  similarity: number;
}

export interface SourceRef {
  fileId: string;
  fileName: string;
  mime?: string | null;
}

export interface TraceEntry {
  value: string;
  sourceFileName: string;
  citation: Citation;
  confidence: number;
  similarity: number;
}

export interface TraceField {
  key: TraceFieldKey;
  entries: TraceEntry[];
  empty: boolean;
}

export interface TraceSection {
  id: TraceSectionId;
  fields: TraceField[];
}

export interface AnswerSummary {
  solution?: string | null;
  affectedVersion?: string | null;
  fixedVersion?: string | null;
}

export interface ConversationMessage {
  role: ConversationRole;
  content: string;
}

/** Frontend session context — backend remains stateless. */
export interface ConversationRequest {
  query: string;
  messages: ConversationMessage[];
  conversationId?: string | null;
}

export interface ClarifyingResponse {
  type: 'clarifying';
  questions: string[];
  missingFields: string[];
}

export interface NoResultsResponse {
  type: 'no_results';
  message: string;
  actions: Array<'upload_files' | 'rephrase_query'>;
}

export interface AnswerResponse {
  type: 'Software Issue Assistant';
  lowConfidence: boolean;
  title: string;
  summary: AnswerSummary;
  sources: SourceRef[];
  tree: TraceSection[];
  overallConfidence: number;
  /** Persisted answer id for feedback / New Issue (O05). */
  answerId?: string | null;
}

export type ConversationResponse = ClarifyingResponse | AnswerResponse | NoResultsResponse;

export interface StreamEvent {
  event: StreamEventType;
  message?: string | null;
  result?: ConversationResponse | null;
}

export const FORBIDDEN_G05_KEYS = [
  'assessment',
  'rating',
  'feedback',
  'score',
  'tags',
  'newIssue',
  'issue',
  'selfAssessment',
  'dimensions',
  'stars',
] as const;

export function assertNoG05Fields(payload: unknown): void {
  const stack: unknown[] = [payload];
  while (stack.length > 0) {
    const current = stack.pop();
    if (Array.isArray(current)) {
      stack.push(...current);
      continue;
    }
    if (current && typeof current === 'object') {
      for (const [key, value] of Object.entries(current as Record<string, unknown>)) {
        if ((FORBIDDEN_G05_KEYS as readonly string[]).includes(key)) {
          throw new Error(`Forbidden g05 field present: ${key}`);
        }
        stack.push(value);
      }
    }
  }
}

export function isClarifying(response: ConversationResponse): response is ClarifyingResponse {
  return response.type === 'clarifying';
}

export function isAnswer(response: ConversationResponse): response is AnswerResponse {
  return response.type === 'Software Issue Assistant';
}

export function isNoResults(response: ConversationResponse): response is NoResultsResponse {
  return response.type === 'no_results';
}
