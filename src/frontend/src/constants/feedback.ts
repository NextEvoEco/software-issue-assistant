/** Knowledge feedback constants aligned with backend contracts. */

export const FEEDBACK_TAGS = [
  'incomplete',
  'inaccurate',
  'irrelevant',
  'missing_evidence',
  'unclear',
  'other',
] as const;

export type FeedbackTag = (typeof FEEDBACK_TAGS)[number];

export const FEEDBACK_TAG_LABELS: Record<FeedbackTag, string> = {
  incomplete: 'Incomplete',
  inaccurate: 'Inaccurate',
  irrelevant: 'Irrelevant',
  missing_evidence: 'Missing evidence',
  unclear: 'Unclear',
  other: 'Other',
};

export const MIN_RATING = 1;
export const MAX_RATING = 10;
export const MAX_COMMENT_LENGTH = 500;

export const ASSESSMENT_DIMENSIONS = [
  'relevance',
  'accuracy',
  'completeness',
  'traceability',
  'actionability',
] as const;

export type AssessmentDimension = (typeof ASSESSMENT_DIMENSIONS)[number];

export const ISSUE_TYPES = ['bug', 'question', 'improvement', 'documentation'] as const;
export const ISSUE_SEVERITIES = ['low', 'medium', 'high', 'critical'] as const;
export const ISSUE_STATUSES = ['open', 'investigating', 'resolved'] as const;

export const TRACE_ISSUE_FIELDS = [
  'solution',
  'workaround',
  'verification',
  'affected_version',
  'fixed_version',
  'problem_description',
  'observed_symptoms',
  'special_environment',
  'dependencies',
  'problem_determination_method',
  'candidate_causes',
  'excluded_causes',
  'confirmed_cause',
] as const;

export type TraceIssueFieldKey = (typeof TRACE_ISSUE_FIELDS)[number];
