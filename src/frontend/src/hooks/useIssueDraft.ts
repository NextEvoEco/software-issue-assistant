import { useCallback, useEffect, useRef, useState } from 'react';
import { createIssue, getIssuePreview } from '../api/feedbackApi';
import type { IssueSeverity, IssueStatus, IssueType, TraceIssueFieldKey } from '../types/feedback';
import { emptyIssueFields } from '../types/feedback';
import { mapIssueError, validateIssueDraft } from '../lib/feedbackValidation';
import type { CreatedIssue, IssueModalPhase, IssuePreview } from '../types/feedback';

export interface IssueDraftState {
  phase: IssueModalPhase;
  preview: IssuePreview | null;
  title: string;
  type: IssueType;
  severity: IssueSeverity;
  status: IssueStatus;
  fields: Record<TraceIssueFieldKey, string>;
  error: string | null;
  created: CreatedIssue | null;
}

const closedState = (): IssueDraftState => ({
  phase: 'closed',
  preview: null,
  title: '',
  type: 'bug',
  severity: 'medium',
  status: 'open',
  fields: emptyIssueFields(),
  error: null,
  created: null,
});

function newIdempotencyKey(): string {
  return `iss-${Date.now()}-${Math.random().toString(36).slice(2, 10)}`;
}

export function useIssueDraft(answerId: string | null | undefined) {
  const [state, setState] = useState<IssueDraftState>(closedState);
  const mounted = useRef(true);
  const submitting = useRef(false);
  const idempotencyKey = useRef(newIdempotencyKey());

  useEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
    };
  }, []);

  useEffect(() => {
    setState(closedState());
    submitting.current = false;
    idempotencyKey.current = newIdempotencyKey();
  }, [answerId]);

  const open = useCallback(async () => {
    if (!answerId) return;
    setState((prev) => ({ ...prev, phase: 'loading', error: null, created: null }));
    try {
      const preview = await getIssuePreview(answerId);
      if (!mounted.current) return;
      setState({
        phase: 'editing',
        preview,
        title: preview.title,
        type: preview.type,
        severity: preview.severity,
        status: preview.status,
        fields: { ...emptyIssueFields(), ...preview.fields },
        error: null,
        created: null,
      });
      idempotencyKey.current = newIdempotencyKey();
    } catch (err) {
      if (!mounted.current) return;
      setState((prev) => ({
        ...prev,
        phase: 'error',
        error: mapIssueError(err),
      }));
    }
  }, [answerId]);

  const close = useCallback(() => {
    setState(closedState());
    submitting.current = false;
  }, []);

  const setTitle = useCallback((title: string) => {
    setState((prev) => ({ ...prev, title, phase: 'editing', error: null }));
  }, []);

  const setType = useCallback((type: IssueType) => {
    setState((prev) => ({ ...prev, type, phase: 'editing' }));
  }, []);

  const setSeverity = useCallback((severity: IssueSeverity) => {
    setState((prev) => ({ ...prev, severity, phase: 'editing' }));
  }, []);

  const setStatus = useCallback((status: IssueStatus) => {
    setState((prev) => ({ ...prev, status, phase: 'editing' }));
  }, []);

  const setField = useCallback((key: TraceIssueFieldKey, value: string) => {
    setState((prev) => ({
      ...prev,
      fields: { ...prev.fields, [key]: value },
      phase: 'editing',
    }));
  }, []);

  const submit = useCallback(async () => {
    if (!answerId || submitting.current) return;
    const draft = {
      title: state.title,
      type: state.type,
      severity: state.severity,
      status: state.status,
      fields: state.fields,
      idempotencyKey: idempotencyKey.current,
    };
    const error = validateIssueDraft(draft);
    if (error) {
      setState((prev) => ({ ...prev, error, phase: 'error' }));
      return;
    }
    submitting.current = true;
    setState((prev) => ({ ...prev, phase: 'submitting', error: null }));
    try {
      const created = await createIssue(answerId, draft);
      if (!mounted.current) return;
      setState((prev) => ({
        ...prev,
        phase: 'success',
        created,
        error: null,
      }));
    } catch (err) {
      if (!mounted.current) return;
      setState((prev) => ({
        ...prev,
        phase: 'error',
        error: mapIssueError(err),
      }));
    } finally {
      submitting.current = false;
    }
  }, [answerId, state.title, state.type, state.severity, state.status, state.fields]);

  return {
    state,
    open,
    close,
    setTitle,
    setType,
    setSeverity,
    setStatus,
    setField,
    submit,
    isOpen: state.phase !== 'closed',
  };
}
