import { useCallback, useEffect, useRef, useState } from 'react';
import {
  getAnswerAssessment,
  getAnswerRating,
  retryAnswerAssessment,
  submitAnswerRating,
} from '../api/feedbackApi';
import { MAX_COMMENT_LENGTH } from '../constants/feedback';
import type { FeedbackTag } from '../constants/feedback';
import {
  isFeedbackEligible,
  mapFeedbackError,
  validateComment,
  validateRating,
  validateTags,
} from '../lib/feedbackValidation';
import type { ConversationResponse } from '../types/conversation';
import type {
  AssessmentView,
  FeedbackRecord,
  FeedbackSubmitPhase,
} from '../types/feedback';

export interface AnswerFeedbackState {
  phase: FeedbackSubmitPhase;
  rating: number | null;
  hoverRating: number | null;
  tags: FeedbackTag[];
  comment: string;
  error: string | null;
  feedback: FeedbackRecord | null;
  assessment: AssessmentView | null;
  assessmentStatus: string | null;
}

const initialState: AnswerFeedbackState = {
  phase: 'idle',
  rating: null,
  hoverRating: null,
  tags: [],
  comment: '',
  error: null,
  feedback: null,
  assessment: null,
  assessmentStatus: null,
};

function newIdempotencyKey(): string {
  return `fb-${Date.now()}-${Math.random().toString(36).slice(2, 10)}`;
}

export function useAnswerFeedback(response: ConversationResponse | null | undefined) {
  const eligible = isFeedbackEligible(response);
  const answerId = eligible && response && 'answerId' in response ? response.answerId : null;
  const [state, setState] = useState<AnswerFeedbackState>(initialState);
  const mounted = useRef(true);
  const submitting = useRef(false);
  const idempotencyKey = useRef(newIdempotencyKey());
  const pollTimer = useRef<number | null>(null);

  useEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
      if (pollTimer.current != null) {
        window.clearInterval(pollTimer.current);
      }
    };
  }, []);

  useEffect(() => {
    setState(initialState);
    submitting.current = false;
    idempotencyKey.current = newIdempotencyKey();
    if (pollTimer.current != null) {
      window.clearInterval(pollTimer.current);
      pollTimer.current = null;
    }
  }, [answerId]);

  const applyRecord = useCallback((record: FeedbackRecord) => {
    if (!mounted.current) return;
    setState((prev) => ({
      ...prev,
      phase: 'submitted',
      rating: record.rating,
      tags: record.tags,
      comment: record.comment ?? '',
      error: null,
      feedback: record,
      assessment: record.assessment,
      assessmentStatus: record.assessmentStatus,
    }));
  }, []);

  const startAssessmentPolling = useCallback(() => {
    if (!answerId || pollTimer.current != null) return;
    pollTimer.current = window.setInterval(() => {
      void (async () => {
        try {
          const payload = await getAnswerAssessment(answerId);
          if (!mounted.current) return;
          setState((prev) => ({
            ...prev,
            assessment: payload.assessment,
            assessmentStatus: payload.assessmentStatus,
          }));
          if (
            payload.assessmentStatus === 'success' ||
            payload.assessmentStatus === 'failure'
          ) {
            if (pollTimer.current != null) {
              window.clearInterval(pollTimer.current);
              pollTimer.current = null;
            }
          }
        } catch {
          // keep pending UI
        }
      })();
    }, 1500);
  }, [answerId]);

  const setRating = useCallback((rating: number) => {
    setState((prev) => ({
      ...prev,
      rating,
      hoverRating: null,
      phase: prev.phase === 'submitted' ? 'submitted' : 'editing',
      error: null,
    }));
  }, []);

  const setHoverRating = useCallback((rating: number | null) => {
    setState((prev) => ({ ...prev, hoverRating: rating }));
  }, []);

  const toggleTag = useCallback((tag: FeedbackTag) => {
    setState((prev) => {
      const exists = prev.tags.includes(tag);
      const tags = exists ? prev.tags.filter((item) => item !== tag) : [...prev.tags, tag];
      return {
        ...prev,
        tags,
        phase: prev.phase === 'submitted' ? 'submitted' : 'editing',
      };
    });
  }, []);

  const setComment = useCallback((comment: string) => {
    setState((prev) => ({
      ...prev,
      comment: comment.slice(0, MAX_COMMENT_LENGTH + 1),
      phase: prev.phase === 'submitted' ? 'submitted' : 'editing',
    }));
  }, []);

  const submit = useCallback(async () => {
    if (!eligible || !answerId || submitting.current || state.phase === 'submitted') return;
    const ratingError = validateRating(state.rating);
    const tagError = validateTags(state.tags);
    const commentError = validateComment(state.comment);
    const error = ratingError ?? tagError ?? commentError;
    if (error || state.rating == null) {
      setState((prev) => ({ ...prev, error: error ?? 'Select a rating before submitting' }));
      return;
    }

    submitting.current = true;
    setState((prev) => ({ ...prev, phase: 'submitting', error: null }));
    try {
      const record = await submitAnswerRating(answerId, {
        rating: state.rating,
        tags: state.tags,
        comment: state.comment.trim() || null,
        idempotencyKey: idempotencyKey.current,
      });
      applyRecord(record);
      startAssessmentPolling();
    } catch (err) {
      if (!mounted.current) return;
      setState((prev) => ({
        ...prev,
        phase: 'error',
        error: mapFeedbackError(err),
      }));
    } finally {
      submitting.current = false;
    }
  }, [
    eligible,
    answerId,
    state.phase,
    state.rating,
    state.tags,
    state.comment,
    applyRecord,
    startAssessmentPolling,
  ]);

  const retryAssessment = useCallback(async () => {
    if (!answerId) return;
    try {
      const payload = await retryAnswerAssessment(answerId);
      if (!mounted.current) return;
      setState((prev) => ({
        ...prev,
        assessment: payload.assessment,
        assessmentStatus: payload.assessmentStatus,
      }));
      startAssessmentPolling();
    } catch (err) {
      if (!mounted.current) return;
      setState((prev) => ({ ...prev, error: mapFeedbackError(err) }));
    }
  }, [answerId, startAssessmentPolling]);

  const loadExisting = useCallback(async () => {
    if (!answerId) return;
    try {
      const record = await getAnswerRating(answerId);
      applyRecord(record);
      if (record.assessmentStatus === 'pending' || record.assessmentStatus === 'running') {
        startAssessmentPolling();
      }
    } catch {
      // no existing feedback
    }
  }, [answerId, applyRecord, startAssessmentPolling]);

  return {
    eligible,
    answerId,
    state,
    setRating,
    setHoverRating,
    toggleTag,
    setComment,
    submit,
    retryAssessment,
    loadExisting,
    canSubmit:
      eligible &&
      state.phase !== 'submitted' &&
      state.phase !== 'submitting' &&
      state.rating != null &&
      state.comment.length <= MAX_COMMENT_LENGTH,
  };
}
