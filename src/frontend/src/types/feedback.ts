import {
  ASSESSMENT_DIMENSIONS,
  FEEDBACK_TAGS,
  ISSUE_SEVERITIES,
  ISSUE_STATUSES,
  ISSUE_TYPES,
  TRACE_ISSUE_FIELDS,
  type AssessmentDimension,
  type FeedbackTag,
  type TraceIssueFieldKey,
} from '../constants/feedback';

export type { AssessmentDimension, FeedbackTag, TraceIssueFieldKey };

export type IssueType = (typeof ISSUE_TYPES)[number];
export type IssueSeverity = (typeof ISSUE_SEVERITIES)[number];
export type IssueStatus = (typeof ISSUE_STATUSES)[number];

export type FeedbackSubmitPhase = 'idle' | 'editing' | 'submitting' | 'submitted' | 'error';
export type AssessmentPhase = 'idle' | 'pending' | 'running' | 'success' | 'failure';
export type IssueModalPhase = 'closed' | 'loading' | 'editing' | 'submitting' | 'success' | 'error';

export interface AssessmentDimensions {
  relevance: number | null;
  accuracy: number | null;
  completeness: number | null;
  traceability: number | null;
  actionability: number | null;
}

export interface AssessmentView {
  status: 'pending' | 'running' | 'success' | 'failure';
  overall: number | null;
  dimensions: AssessmentDimensions;
  notes: string | null;
  error: string | null;
}

export interface FeedbackRecord {
  id: string;
  answerId: string;
  rating: number;
  tags: FeedbackTag[];
  comment: string | null;
  assessmentStatus: string;
  assessment: AssessmentView | null;
  createdAt: string | null;
}

export interface FeedbackSubmitRequest {
  rating: number;
  tags: FeedbackTag[];
  comment?: string | null;
  idempotencyKey?: string;
}

export interface IssuePreview {
  answerId: string;
  title: string;
  type: IssueType;
  severity: IssueSeverity;
  status: IssueStatus;
  source: Record<string, unknown>;
  fields: Record<TraceIssueFieldKey, string>;
  evidence: Array<Record<string, unknown>>;
  query: string;
  answerSnapshot: Record<string, unknown>;
}

export interface IssueCreateRequest {
  title: string;
  type: IssueType;
  severity: IssueSeverity;
  status?: IssueStatus;
  fields: Partial<Record<TraceIssueFieldKey, string>>;
  idempotencyKey?: string;
}

export interface CreatedIssue {
  id: string;
  answerId: string;
  title: string;
  type: string;
  severity: string;
  status: string;
  fields: Record<string, string>;
  evidence: Array<Record<string, unknown>>;
  source: Record<string, unknown>;
  query: string;
  createdAt: string | null;
}

export function isFeedbackTag(value: string): value is FeedbackTag {
  return (FEEDBACK_TAGS as readonly string[]).includes(value);
}

export function isAssessmentDimension(value: string): value is AssessmentDimension {
  return (ASSESSMENT_DIMENSIONS as readonly string[]).includes(value);
}

export function emptyIssueFields(): Record<TraceIssueFieldKey, string> {
  return Object.fromEntries(TRACE_ISSUE_FIELDS.map((key) => [key, ''])) as Record<
    TraceIssueFieldKey,
    string
  >;
}

export function isIssueType(value: string): value is IssueType {
  return (ISSUE_TYPES as readonly string[]).includes(value);
}

export function isIssueSeverity(value: string): value is IssueSeverity {
  return (ISSUE_SEVERITIES as readonly string[]).includes(value);
}

export function isIssueStatus(value: string): value is IssueStatus {
  return (ISSUE_STATUSES as readonly string[]).includes(value);
}
