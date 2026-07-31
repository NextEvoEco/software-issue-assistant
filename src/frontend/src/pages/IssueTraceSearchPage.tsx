import { useEffect, useRef, type FormEvent } from 'react';
import { useChatSession } from '../hooks/useChatSession';
import { ClarifyingCard } from '../components/chat/ClarifyingCard';
import { NoResultsCard } from '../components/chat/NoResultsCard';
import { TraceAnswerWithIssue } from '../components/feedback/TraceAnswerWithIssue';
import styles from './IssueTraceSearchPage.module.css';

export function IssueTraceSearchPage() {
  const { state, dispatch, submit, cancel, retryLast } = useChatSession();
  const bottomRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [state.messages, state.streaming]);

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    void submit();
  }

  return (
    <div className={styles.page}>
      <header className={styles.header}>
        <div>
          <h1>Issue Trace Search</h1>
          <p>Describe a support problem to retrieve grounded evidence.</p>
        </div>
        <div className={styles.meta}>
          <span className={styles.badge}>Software Issue Assistant</span>
          <span
            className={styles.statusDot}
            data-active={state.streaming ? 'true' : 'false'}
            aria-label={state.streaming ? 'Streaming' : 'Idle'}
          />
        </div>
      </header>

      <div className={styles.messages} aria-live="polite">
        {state.messages.length === 0 ? (
          <p className={styles.empty}>Ask a support question to begin.</p>
        ) : null}
        {state.messages.map((message) => {
          if (message.role === 'user') {
            return (
              <article key={message.id} className={styles.userBubble}>
                {message.content}
              </article>
            );
          }
          if (message.streaming) {
            return (
              <article key={message.id} className={styles.assistantPending}>
                Thinking…
              </article>
            );
          }
          if (message.error) {
            return (
              <article key={message.id} className={styles.errorCard}>
                <p>{message.error}</p>
                <button type="button" onClick={retryLast} aria-label="Retry last question">
                  Retry
                </button>
              </article>
            );
          }
          if (!message.response) return null;
          if (message.response.type === 'clarifying') {
            return <ClarifyingCard key={message.id} response={message.response} />;
          }
          if (message.response.type === 'no_results') {
            return (
              <NoResultsCard
                key={message.id}
                response={message.response}
                onRephrase={() => {
                  dispatch({ type: 'clearInput' });
                  inputRef.current?.focus();
                }}
              />
            );
          }
          return (
            <TraceAnswerWithIssue
              key={message.id}
              response={message.response}
              expanded={Boolean(state.expandedTrace[message.id])}
              onToggle={() => dispatch({ type: 'toggleTrace', id: message.id })}
            />
          );
        })}
        <div ref={bottomRef} />
      </div>

      <form className={styles.composer} onSubmit={onSubmit}>
        <label className={styles.srOnly} htmlFor="chat-input">
          Question
        </label>
        <textarea
          id="chat-input"
          ref={inputRef}
          value={state.input}
          disabled={state.streaming}
          placeholder="Describe the problem, symptoms, and version…"
          onChange={(event) => dispatch({ type: 'setInput', value: event.target.value })}
          onKeyDown={(event) => {
            if (event.key === 'Enter' && !event.shiftKey) {
              event.preventDefault();
              void submit();
            }
          }}
        />
        <div className={styles.composerActions}>
          {state.streaming ? (
            <button type="button" onClick={cancel} aria-label="Cancel request">
              Cancel
            </button>
          ) : (
            <button type="submit" aria-label="Send question" disabled={!state.input.trim()}>
              Send
            </button>
          )}
        </div>
      </form>
      {state.error ? <p className={styles.formError}>{state.error}</p> : null}
    </div>
  );
}
