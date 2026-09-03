import { useState } from "react";

interface IssueRecord {
  id: string;
  sourceQuery: string;
  documentType: string;
  creator: string;
  status: string;
  fieldsCaptured: number;
}

const seedIssues: IssueRecord[] = [
  { id: "ISSUE-2043", sourceQuery: "app crashes on startup", documentType: "issue", creator: "alice@example.com", status: "open", fieldsCaptured: 6 },
  { id: "ISSUE-2044", sourceQuery: "slow query on report page", documentType: "issue", creator: "bob@example.com", status: "enriched", fieldsCaptured: 9 },
];

export function FeedbackHistoryScreen() {
  const [creator, setCreator] = useState("all");
  const [status, setStatus] = useState("all");
  const [query, setQuery] = useState("");
  const [selectedId, setSelectedId] = useState<string | null>(seedIssues[0].id);

  const visible = seedIssues.filter((issue) => {
    if (creator !== "all" && issue.creator !== creator) return false;
    if (status !== "all" && issue.status !== status) return false;
    if (query && !issue.sourceQuery.toLowerCase().includes(query.toLowerCase())) return false;
    return true;
  });
  const selected = seedIssues.find((issue) => issue.id === selectedId) ?? null;
  const openCount = seedIssues.filter((issue) => issue.status === "open").length;
  const fieldsCaptured = seedIssues.reduce((total, issue) => total + issue.fieldsCaptured, 0);

  return (
    <section className="feedback-history-screen" aria-labelledby="feedback-history-title">
      <header className="settings-hero">
        <div>
          <h2 id="feedback-history-title">Feedback History</h2>
          <p>Review feedback and New Issue enrichment records.</p>
        </div>
      </header>

      <div className="stat-row" role="group" aria-label="Feedback history summary">
        <div className="stat-card">
          <span className="stat-label">Open</span>
          <strong className="stat-value">{openCount}</strong>
        </div>
        <div className="stat-card">
          <span className="stat-label">Fields captured</span>
          <strong className="stat-value">{fieldsCaptured}</strong>
        </div>
      </div>

      <div className="split-layout">
        <section className="panel settings-card" aria-label="Issue list">
          <div className="filter-row">
            <label>
              Search
              <input value={query} onChange={(event) => setQuery(event.target.value)} />
            </label>
            <label>
              Creator
              <select value={creator} onChange={(event) => setCreator(event.target.value)}>
                <option value="all">All creators</option>
                <option value="alice@example.com">alice@example.com</option>
                <option value="bob@example.com">bob@example.com</option>
              </select>
            </label>
            <label>
              Status
              <select value={status} onChange={(event) => setStatus(event.target.value)}>
                <option value="all">All statuses</option>
                <option value="open">Open</option>
                <option value="enriched">Enriched</option>
              </select>
            </label>
          </div>
          <ul className="file-rows">
            {visible.map((issue) => (
              <li key={issue.id}>
                <button
                  type="button"
                  className={issue.id === selectedId ? "file-row active" : "file-row"}
                  onClick={() => setSelectedId(issue.id)}
                >
                  <strong>{issue.id}</strong>
                  <span className="muted">
                    {issue.sourceQuery} · {issue.status} · {issue.fieldsCaptured} / 15 fields
                  </span>
                </button>
              </li>
            ))}
          </ul>
        </section>

        <aside className="panel settings-card" aria-label="Issue detail">
          {selected ? (
            <div>
              <h3>{selected.id}</h3>
              <p className="muted">
                Document type: {selected.documentType} · {selected.fieldsCaptured} / 15 RAG fields captured
              </p>
              <p>Created by {selected.creator}. Status: {selected.status}.</p>
            </div>
          ) : (
            <p className="muted">Select an issue to view its details.</p>
          )}
        </aside>
      </div>
    </section>
  );
}
