import { useEffect, useId, useRef } from 'react';
import {
  ISSUE_SEVERITIES,
  ISSUE_STATUSES,
  ISSUE_TYPES,
  TRACE_ISSUE_FIELDS,
} from '../../constants/feedback';
import type { useIssueDraft } from '../../hooks/useIssueDraft';
import styles from './NewIssueModal.module.css';

type IssueDraftApi = ReturnType<typeof useIssueDraft>;

interface NewIssueModalProps {
  draft: IssueDraftApi;
}

export function NewIssueModal({ draft }: NewIssueModalProps) {
  const { state, close, setTitle, setType, setSeverity, setStatus, setField, submit } = draft;
  const titleId = useId();
  const dialogRef = useRef<HTMLDivElement>(null);
  const previouslyFocused = useRef<HTMLElement | null>(null);

  useEffect(() => {
    if (!draft.isOpen) return;
    previouslyFocused.current = document.activeElement as HTMLElement | null;
    const node = dialogRef.current;
    const focusable = node?.querySelectorAll<HTMLElement>(
      'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])',
    );
    focusable?.[0]?.focus();

    function onKeyDown(event: KeyboardEvent) {
      if (event.key === 'Escape') {
        event.preventDefault();
        close();
        return;
      }
      if (event.key !== 'Tab' || !node) return;
      const items = Array.from(
        node.querySelectorAll<HTMLElement>(
          'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])',
        ),
      ).filter((el) => !el.hasAttribute('disabled'));
      if (items.length === 0) return;
      const first = items[0];
      const last = items[items.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }

    document.addEventListener('keydown', onKeyDown);
    return () => {
      document.removeEventListener('keydown', onKeyDown);
      previouslyFocused.current?.focus();
    };
  }, [draft.isOpen, close]);

  if (!draft.isOpen) return null;

  const filledCount = TRACE_ISSUE_FIELDS.filter((key) => state.fields[key]?.trim()).length;

  return (
    <div className={styles.backdrop} role="presentation" onMouseDown={close}>
      <div
        ref={dialogRef}
        className={styles.dialog}
        role="dialog"
        aria-modal="true"
        aria-labelledby={titleId}
        data-testid="new-issue-modal"
        onMouseDown={(event) => event.stopPropagation()}
      >
        <header className={styles.header}>
          <h2 id={titleId}>New Issue</h2>
          <button type="button" className={styles.iconButton} onClick={close} aria-label="Close">
            ×
          </button>
        </header>

        <div className={styles.body}>
          {state.phase === 'loading' ? <p>Loading preview…</p> : null}

          {state.phase !== 'loading' ? (
            <>
              <div className={styles.metaGrid}>
                <label>
                  Title
                  <input value={state.title} onChange={(e) => setTitle(e.target.value)} />
                </label>
                <label>
                  Type
                  <select
                    value={state.type}
                    onChange={(e) => setType(e.target.value as typeof state.type)}
                  >
                    {ISSUE_TYPES.map((type) => (
                      <option key={type} value={type}>
                        {type}
                      </option>
                    ))}
                  </select>
                </label>
                <label>
                  Severity
                  <select
                    value={state.severity}
                    onChange={(e) => setSeverity(e.target.value as typeof state.severity)}
                  >
                    {ISSUE_SEVERITIES.map((severity) => (
                      <option key={severity} value={severity}>
                        {severity}
                      </option>
                    ))}
                  </select>
                </label>
                <label>
                  Status
                  <select
                    value={state.status}
                    onChange={(e) => setStatus(e.target.value as typeof state.status)}
                  >
                    {ISSUE_STATUSES.map((status) => (
                      <option key={status} value={status}>
                        {status}
                      </option>
                    ))}
                  </select>
                </label>
              </div>

              <section className={styles.source}>
                <h3>Source (read-only)</h3>
                <dl>
                  <div>
                    <dt>Query</dt>
                    <dd>{state.preview?.query}</dd>
                  </div>
                  <div>
                    <dt>File</dt>
                    <dd>{String(state.preview?.source.fileName ?? '—')}</dd>
                  </div>
                  <div>
                    <dt>Evidence</dt>
                    <dd>{state.preview?.evidence.length ?? 0} link(s)</dd>
                  </div>
                </dl>
              </section>

              <section className={styles.fields}>
                <h3>Problem Trace fields</h3>
                <div className={styles.fieldGrid}>
                  {TRACE_ISSUE_FIELDS.map((key) => (
                    <label key={key}>
                      {key}
                      <textarea
                        rows={2}
                        value={state.fields[key]}
                        onChange={(e) => setField(key, e.target.value)}
                      />
                    </label>
                  ))}
                </div>
              </section>
            </>
          ) : null}

          {state.error ? (
            <p className={styles.error} role="alert">
              {state.error}
            </p>
          ) : null}
        </div>

        <footer className={styles.footer}>
          <span className={styles.count}>
            {filledCount}/{TRACE_ISSUE_FIELDS.length} fields filled
          </span>
          <div className={styles.actions}>
            <button type="button" className={styles.secondary} onClick={close}>
              Cancel
            </button>
            <button
              type="button"
              className={styles.primary}
              disabled={state.phase === 'submitting' || state.phase === 'loading'}
              onClick={() => {
                void submit();
              }}
            >
              {state.phase === 'submitting' ? 'Creating…' : 'Create Issue'}
            </button>
          </div>
        </footer>
      </div>
    </div>
  );
}

interface ToastProps {
  message: string | null;
  onDismiss: () => void;
}

export function SuccessToast({ message, onDismiss }: ToastProps) {
  useEffect(() => {
    if (!message) return;
    const timer = window.setTimeout(onDismiss, 4000);
    return () => window.clearTimeout(timer);
  }, [message, onDismiss]);

  if (!message) return null;
  return (
    <div className={styles.toast} role="status" data-testid="issue-toast">
      {message}
      <button type="button" onClick={onDismiss} aria-label="Dismiss">
        ×
      </button>
    </div>
  );
}
