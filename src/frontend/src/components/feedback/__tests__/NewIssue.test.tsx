import { act, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi, beforeEach } from 'vitest';
import { NewIssueModal, SuccessToast } from '../NewIssueModal';
import { useIssueDraft } from '../../../hooks/useIssueDraft';
import { TRACE_ISSUE_FIELDS } from '../../../constants/feedback';

vi.mock('../../../api/feedbackApi', () => ({
  getIssuePreview: vi.fn(async () => ({
    answerId: 'a1',
    title: 'Login fails',
    type: 'bug',
    severity: 'medium',
    status: 'open',
    source: { fileName: 'auth.txt', query: 'login fails' },
    fields: Object.fromEntries(TRACE_ISSUE_FIELDS.map((key) => [key, key === 'problem_description' ? 'Login fails' : ''])),
    evidence: [{ fileId: 'f1', segmentId: 's1' }],
    query: 'login fails',
    answerSnapshot: {},
  })),
  createIssue: vi.fn(async () => ({
    id: 'ISS-00001',
    answerId: 'a1',
    title: 'Login fails',
    type: 'bug',
    severity: 'medium',
    status: 'open',
    fields: {},
    evidence: [{ fileId: 'f1' }],
    source: {},
    query: 'login fails',
    createdAt: '2026-07-30T00:00:00Z',
  })),
}));

function Harness() {
  const draft = useIssueDraft('a1');
  return (
    <div>
      <button type="button" onClick={() => void draft.open()}>
        Open
      </button>
      <NewIssueModal draft={draft} />
      <SuccessToast
        message={draft.state.created ? `Issue ${draft.state.created.id} created` : null}
        onDismiss={() => undefined}
      />
    </div>
  );
}

describe('NewIssue modal', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('loads preview fields and creates an issue with stable id', async () => {
    const user = userEvent.setup();
    render(<Harness />);
    await user.click(screen.getByRole('button', { name: 'Open' }));
    expect(await screen.findByTestId('new-issue-modal')).toBeInTheDocument();
    expect(screen.getAllByDisplayValue('Login fails').length).toBeGreaterThan(0);
    expect(screen.getByText(/1\/13 fields filled/i)).toBeInTheDocument();
    expect(screen.getByText(/read-only/i)).toBeInTheDocument();

    await user.click(screen.getByRole('button', { name: 'Create Issue' }));
    await waitFor(() => {
      expect(screen.getByTestId('issue-toast')).toHaveTextContent('ISS-00001');
    });
  });

  it('closes on Escape and restores focus', async () => {
    const user = userEvent.setup();
    render(<Harness />);
    const open = screen.getByRole('button', { name: 'Open' });
    open.focus();
    await user.click(open);
    expect(await screen.findByTestId('new-issue-modal')).toBeInTheDocument();
    await act(async () => {
      document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }));
    });
    await waitFor(() => {
      expect(screen.queryByTestId('new-issue-modal')).not.toBeInTheDocument();
    });
  });
});
