import { useState, type FormEvent } from 'react';

import { ApiError } from '@shared/api/client';
import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Tag } from '@shared/ui/Tag';
import { TextField } from '@shared/ui/TextField';

import { FeedbackPanel } from '../feedback/FeedbackPanel';
import { consult, type SearchMessage, type SearchResponse } from './searchApi';

function stateLabel(state: SearchResponse['state']): string {
  if (state === 'clarifying') return 'Clarifying';
  if (state === 'low_confidence') return 'Low confidence';
  if (state === 'no_results') return 'No results';
  return 'Answering';
}

function stateTone(state: SearchResponse['state']): 'primary' | 'warning' | 'danger' | 'success' {
  if (state === 'clarifying') return 'primary';
  if (state === 'low_confidence') return 'warning';
  if (state === 'no_results') return 'danger';
  return 'success';
}

export function SearchPage() {
  const { client, user } = useSession();
  const [draft, setDraft] = useState('');
  const [messages, setMessages] = useState<SearchMessage[]>([]);
  const [result, setResult] = useState<SearchResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);
  const [traceOpen, setTraceOpen] = useState(false);

  async function run(nextMessages: SearchMessage[], skip = false) {
    setPending(true);
    setError(null);
    try {
      const response = await consult({ messages: nextMessages, skip_clarification: skip }, client);
      setResult(response);
      if (response.state !== 'clarifying') {
        setMessages([...nextMessages, { role: 'assistant', content: response.summary }]);
      } else {
        setMessages(nextMessages);
      }
    } catch (caught: unknown) {
      setError(caught instanceof ApiError ? caught.message : 'Unable to search.');
    } finally {
      setPending(false);
    }
  }

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    const text = draft.trim();
    if (!text) return;
    setDraft('');
    void run([...messages.filter((item) => item.role === 'user'), { role: 'user', content: text }]);
  }

  const groups = ['Problem Profile', 'Cause & Scope', 'Resolution'];
  const latestQuestion = [...messages].reverse().find((item) => item.role === 'user')?.content ?? '';

  return (
    <section className="workspace">
      <div className="workspace__topline">
        <div>
          Search <span className="muted">/</span> <strong>Problem Trace</strong>
        </div>
        <div className="workspace__top-actions">
          {result ? <Tag tone={stateTone(result.state)}>{stateLabel(result.state)}</Tag> : null}
          <span>{user?.email}</span>
        </div>
      </div>
      <header className="workspace__hero">
        <div>
          <h1>Problem Trace Search</h1>
          <p className="subtitle">Ask a support question. The backend stays stateless; this page keeps the conversation.</p>
        </div>
      </header>
      <div className="workspace__content">
        {error ? <Callout tone="error">{error}</Callout> : null}
        {pending ? (
          <Callout tone="info">Answering… retrieving evidence and assembling the Problem Trace.</Callout>
        ) : null}
        <ol className="chat-log">
          {messages.map((item, index) => (
            <li key={`${item.role}-${index}`} className={`chat-bubble chat-bubble--${item.role}`}>
              <strong>{item.role === 'user' ? 'You' : 'Assistant'}</strong>
              <p>{item.content}</p>
            </li>
          ))}
        </ol>
        {result?.state === 'clarifying' && result.clarification ? (
          <section className="card">
            <h2>Clarification needed</h2>
            <p>{result.clarification.prompt}</p>
            <div className="form-actions">
              {result.clarification.options.map((option) => (
                <Button
                  key={option}
                  onClick={() => {
                    if (option.toLowerCase().includes('skip')) {
                      void run(messages, true);
                      return;
                    }
                    void run([...messages, { role: 'user', content: option }]);
                  }}
                >
                  {option}
                </Button>
              ))}
            </div>
          </section>
        ) : null}
        {result && result.state !== 'clarifying' ? (
          <section className="card">
            {result.state === 'low_confidence' ? (
              <Callout tone="warning">
                Average similarity is {(result.avg_similarity * 100).toFixed(0)}%, below the 60% threshold.
                Treat this answer as a starting point, not a confirmed diagnosis.
              </Callout>
            ) : null}
            {result.state === 'no_results' ? (
              <Callout tone="error">{result.summary}</Callout>
            ) : (
              <Callout tone="success">
                Confidence {result.confidence}% · average similarity {(result.avg_similarity * 100).toFixed(0)}%
              </Callout>
            )}
            <p className="subtitle">{result.summary}</p>
            {groups.map((group) => (
              <div key={group} className="field-group">
                <div className="field-group-title">{group}</div>
                <div className="field-list">
                  {result.fields
                    .filter((row) => row.category === group)
                    .map((row) => (
                      <span key={row.field_id} className={`field-tag${row.covered ? ' field-tag--covered' : ''}`}>
                        {row.field_id}
                        {row.covered ? '' : ' (missing)'}
                      </span>
                    ))}
                </div>
              </div>
            ))}
            <div className="form-actions">
              <Button onClick={() => setTraceOpen((open) => !open)}>
                {traceOpen ? 'Hide trace' : 'Show trace'}
              </Button>
            </div>
            {traceOpen ? (
              <ol className="trace-list">
                {result.fields.map((row) => (
                  <li key={row.field_id}>
                    <strong>{row.field_id}</strong>
                    <div className="muted">
                      {row.covered
                        ? `${row.value} — ${row.source_file} ${row.location} · similarity ${((row.similarity ?? 0) * 100).toFixed(0)}% · confidence ${result.confidence}%`
                        : 'Missing — no retrieved evidence.'}
                    </div>
                  </li>
                ))}
              </ol>
            ) : null}
          </section>
        ) : null}
        {result && (result.state === 'answering' || result.state === 'low_confidence') ? (
          <FeedbackPanel result={result} query={latestQuestion} />
        ) : null}
        <form className="stack" onSubmit={onSubmit}>
          <TextField
            label="Support question"
            value={draft}
            onChange={(event) => setDraft(event.target.value)}
            placeholder="Describe the incident, symptoms, and environment"
          />
          <div className="form-actions">
            <Button type="submit" variant="primary" loading={pending}>
              Search
            </Button>
          </div>
        </form>
      </div>
    </section>
  );
}
