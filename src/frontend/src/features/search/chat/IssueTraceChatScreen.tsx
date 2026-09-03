import { useState } from "react";

import { FeedbackPanel } from "../../feedback/panel/FeedbackPanel";
import { NewIssueModal } from "../../feedback/issues/NewIssueModal";

interface AnswerField {
  name: string;
  covered: boolean;
}

interface StructuredAnswer {
  state: "answering" | "lowConfidence" | "no_results";
  confidence: number;
  confidenceBand: "high" | "medium" | "low";
  categories: { key: string; label: string; fields: AnswerField[] }[];
  trace: { field: string; value: string; source: string; similarity: number }[];
}

type Turn =
  | { kind: "question"; text: string }
  | { kind: "clarification"; questions: string[] }
  | { kind: "status"; text: string }
  | { kind: "answer"; answer: StructuredAnswer };

const answerCategories: { key: string; label: string; fields: string[] }[] = [
  { key: "problem_profile", label: "Problem Profile", fields: ["problem_description", "observed_symptoms", "problem_determination_method", "special_environment", "dependencies"] },
  { key: "cause_scope", label: "Cause & Scope", fields: ["suspected_cause", "confirmed_cause", "affected_version", "impact", "missing_information"] },
  { key: "resolution", label: "Resolution", fields: ["solution", "workaround", "verification", "fixed_version", "decision"] },
];

function buildAnswer(): StructuredAnswer {
  const covered = new Set(["problem_description", "observed_symptoms", "affected_version", "solution", "verification"]);
  return {
    state: "answering",
    confidence: 86,
    confidenceBand: "high",
    categories: answerCategories.map((category) => ({
      key: category.key,
      label: category.label,
      fields: category.fields.map((name) => ({ name, covered: covered.has(name) })),
    })),
    trace: [
      { field: "solution", value: "Guard the missing config key", source: "incident-2043.md", similarity: 0.88 },
      { field: "problem_description", value: "App crashes on startup", source: "incident-2043.md", similarity: 0.86 },
    ],
  };
}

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
  const [traceOpen, setTraceOpen] = useState(false);
  const [newIssueOpen, setNewIssueOpen] = useState(false);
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
      next.push({ kind: "answer", answer: buildAnswer() });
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
              {turn.kind === "answer" ? (
                <div className="answer-card" aria-label="Problem Trace answer">
                  <div className="answer-confidence">
                    <span
                      className={`tag ${turn.answer.confidenceBand === "low" ? "tag-red" : turn.answer.confidenceBand === "medium" ? "tag-blue" : "tag-green"}`}
                    >
                      Confidence {turn.answer.confidence}% · {turn.answer.confidenceBand}
                    </span>
                    <span className="answer-state">{turn.answer.state}</span>
                  </div>
                  <div className="rag-coverage" aria-label="Answer field coverage">
                    {turn.answer.categories.map((category) => (
                      <div key={category.key} className="rag-category">
                        <h5>{category.label}</h5>
                        <ul className="rag-fields">
                          {category.fields.map((field) => (
                            <li key={field.name} className={field.covered ? "field covered" : "field missing"}>
                              <span aria-hidden="true">{field.covered ? "●" : "○"}</span> {field.name}{" "}
                              <span className="field-status">{field.covered ? "covered" : "missing"}</span>
                            </li>
                          ))}
                        </ul>
                      </div>
                    ))}
                  </div>
                  <button type="button" onClick={() => setTraceOpen((open) => !open)}>
                    {traceOpen ? "Hide full trace" : "Show full trace"}
                  </button>
                  {traceOpen ? (
                    <ul className="trace-blocks" aria-label="Inline trace">
                      {turn.answer.trace.map((block) => (
                        <li key={block.field}>
                          <strong>{block.field}</strong>: {block.value}{" "}
                          <span className="muted">
                            source {block.source} · similarity {block.similarity}
                          </span>
                        </li>
                      ))}
                    </ul>
                  ) : null}
                  <FeedbackPanel />
                  <div className="auth-actions end">
                    <button type="button" onClick={() => setNewIssueOpen(true)}>
                      Create New Issue
                    </button>
                  </div>
                  {newIssueOpen ? <NewIssueModal onClose={() => setNewIssueOpen(false)} /> : null}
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
