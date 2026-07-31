import {
  FEEDBACK_TAGS,
  ISSUE_SEVERITIES,
  ISSUE_TYPES,
  MAX_COMMENT_LENGTH,
  MAX_RATING,
  MIN_RATING,
  TRACE_ISSUE_FIELDS,
  type FeedbackTag,
} from '../constants/feedback';
import type { ConversationResponse } from '../types/conversation';
import { isAnswer } from '../types/conversation';
import type { IssueCreateRequest } from '../types/feedback';
import { isFeedbackTag, isIssueSeverity, isIssueType } from '../types/feedback';

export function isFeedbackEligible(response: ConversationResponse | null | undefined): boolean {
  return Boolean(response && isAnswer(response) && response.answerId);
}

export function validateRating(rating: number | null): string | null {
  if (rating == null) return 'Select a rating before submitting';
  if (!Number.isInteger(rating) || rating < MIN_RATING || rating > MAX_RATING) {
    return `Rating must be an integer from ${MIN_RATING} to ${MAX_RATING}`;
  }
  return null;
}

export function validateComment(comment: string): string | null {
  if (comment.length > MAX_COMMENT_LENGTH) {
    return `Comment must be at most ${MAX_COMMENT_LENGTH} characters`;
  }
  return null;
}

export function validateTags(tags: string[]): string | null {
  const invalid = tags.filter((tag) => !isFeedbackTag(tag));
  if (invalid.length > 0) {
    return `Invalid tags: ${invalid.join(', ')}`;
  }
  return null;
}

export function normalizeTags(tags: string[]): FeedbackTag[] {
  return tags.filter((tag): tag is FeedbackTag => isFeedbackTag(tag));
}

export function validateIssueDraft(draft: IssueCreateRequest): string | null {
  if (!draft.title.trim()) return 'Title is required';
  if (!isIssueType(draft.type)) return 'Invalid issue type';
  if (!isIssueSeverity(draft.severity)) return 'Invalid severity';
  const unknownKeys = Object.keys(draft.fields).filter(
    (key) => !(TRACE_ISSUE_FIELDS as readonly string[]).includes(key),
  );
  if (unknownKeys.length > 0) {
    return `Unknown trace fields: ${unknownKeys.join(', ')}`;
  }
  return null;
}

export function mapFeedbackError(error: unknown): string {
  if (error instanceof Error && error.message) return error.message;
  return 'Unable to submit feedback';
}

export function mapIssueError(error: unknown): string {
  if (error instanceof Error && error.message) return error.message;
  return 'Unable to create issue';
}

export { FEEDBACK_TAGS, ISSUE_TYPES, ISSUE_SEVERITIES, MAX_COMMENT_LENGTH };
