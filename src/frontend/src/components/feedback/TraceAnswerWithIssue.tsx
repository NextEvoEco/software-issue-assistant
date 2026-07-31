import { useCallback, useEffect, useState } from 'react';
import { useIssueDraft } from '../../hooks/useIssueDraft';
import type { AnswerResponse } from '../../types/conversation';
import { TraceAnswerCard } from '../chat/TraceAnswerCard';
import { NewIssueModal, SuccessToast } from './NewIssueModal';

interface TraceAnswerWithIssueProps {
  response: AnswerResponse;
  expanded: boolean;
  onToggle: () => void;
}

export function TraceAnswerWithIssue({
  response,
  expanded,
  onToggle,
}: TraceAnswerWithIssueProps) {
  const draft = useIssueDraft(response.answerId);
  const [toast, setToast] = useState<string | null>(null);
  const createdId = draft.state.created?.id;
  const phase = draft.state.phase;
  const close = draft.close;

  useEffect(() => {
    if (phase === 'success' && createdId) {
      setToast(`Issue ${createdId} created`);
      close();
    }
  }, [phase, createdId, close]);

  const dismissToast = useCallback(() => setToast(null), []);

  return (
    <>
      <TraceAnswerCard
        response={response}
        expanded={expanded}
        onToggle={onToggle}
        onNewIssue={() => {
          void draft.open();
        }}
      />
      <NewIssueModal draft={draft} />
      <SuccessToast message={toast} onDismiss={dismissToast} />
    </>
  );
}
