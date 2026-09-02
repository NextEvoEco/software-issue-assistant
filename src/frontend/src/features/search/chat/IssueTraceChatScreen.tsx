import { useState } from "react";

type Turn =
  | { kind: "question"; text: string }
  | { kind: "clarification"; questions: string[] }
  | { kind: "status"; text: string };

const clarificationQuestions = [
  "What environment and version does the problem occur in?",
  "What symptoms or error messages have you observed?",
];

export function IssueTraceChatScreen({
  blocked = false,
  conversationContext,
  onConversationContextChange,
}: {
  blocked?: boolean;
  conversationContext?: string;
  onConversationContextChange?: (value: string) => void;
}) {
  const [question, setQuestion] = useState("");
  const [history, setHistory] = useState<Turn[]>([]);
  const [localContext, setLocalContext] = useState("");
  const contextValue = conversationContext ?? localContext;
  const setContextValue = onConversationContextChange ?? setLocalContext;

  function needsClarification(text: string) {
    return text.trim().split(/\s+/).length < 6;
  }

  function submit(skipClarification: boolean) {
    const text = question.trim();
    if (!text) {
      return;
    }
    const next: Turn[] = [...history, { kind: "question", text }];
    if (blocked) {
      next.push({ kind: "status", text: "Search is blocked until an administrator completes the LLM configuration." });
    } else if (!skipClarification && needsClarification(text)) {
      next.push({ kind: "clarification", questions: clarificationQuestions });
    } else {
      next.push({ kind: "status", text: "Ready for retrieval — searching the Problem Trace evidence." });
    }
    setHistory(next);
    setQuestion("");
  }

  return (
    <section className="chat-screen" aria-labelledby="chat-title">
      <header className="settings-hero">
        <div>
          <h2 id="chat-title">Problem Trace Search</h2>
          <p>Ask a support question and refine it through clarification.</p>
        </div>
      </header>

      {blocked ? (
        <div className="callout error" role="alert">
          Search is blocked until an administrator completes the LLM configuration.
        </div>
      ) : null}

      <section className="panel settings-card">
        <ol className="chat-history" aria-label="Conversation history">
          {history.map((turn, index) => (
            <li key={index} className={`chat-turn chat-${turn.kind}`}>
              {turn.kind === "question" ? <p>{turn.text}</p> : null}
              {turn.kind === "status" ? <p className="muted">{turn.text}</p> : null}
              {turn.kind === "clarification" ? (
                <div>
                  <p>Please clarify:</p>
                  <ul>
                    {turn.questions.map((item) => (
                      <li key={item}>{item}</li>
                    ))}
                  </ul>
                </div>
              ) : null}
            </li>
          ))}
        </ol>

        <label>
          Conversation context
          <textarea
            value={contextValue}
            onChange={(event) => setContextValue(event.target.value)}
          />
        </label>
        <label>
          Your question
          <textarea value={question} onChange={(event) => setQuestion(event.target.value)} />
        </label>
        <div className="auth-actions end">
          <button type="button" onClick={() => submit(true)}>
            Skip clarification
          </button>
          <button className="primary-button" type="button" onClick={() => submit(false)}>
            Send
          </button>
        </div>
      </section>
    </section>
  );
}
