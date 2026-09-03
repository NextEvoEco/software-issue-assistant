const dimensions = ["relevance", "accuracy", "completeness", "traceability", "actionability"] as const;

interface Summary {
  averageRatingTen: number;
  ratedCount: number;
  lowScoringCount: number;
  newIssuesCreated: number;
  dimensionTrends: Record<(typeof dimensions)[number], number>;
}

const seed: Summary = {
  averageRatingTen: 8.2,
  ratedCount: 24,
  lowScoringCount: 3,
  newIssuesCreated: 5,
  dimensionTrends: {
    relevance: 8.6,
    accuracy: 8.1,
    completeness: 7.4,
    traceability: 8.9,
    actionability: 7.8,
  },
};

export function ChatHistoryScreen({ summary = seed }: { summary?: Summary }) {
  return (
    <section className="chat-history-screen" aria-labelledby="chat-history-title">
      <header className="settings-hero">
        <div>
          <h2 id="chat-history-title">Chat History</h2>
          <p>Answer quality and knowledge enrichment over completed consultations.</p>
        </div>
      </header>

      <div className="stat-row" role="group" aria-label="Chat history summary">
        <div className="stat-card">
          <span className="stat-label">Average rating</span>
          <strong className="stat-value">{summary.averageRatingTen.toFixed(1)} / 10</strong>
        </div>
        <div className="stat-card">
          <span className="stat-label">Rated conversations</span>
          <strong className="stat-value">{summary.ratedCount}</strong>
        </div>
        <div className="stat-card">
          <span className="stat-label">Low-scoring</span>
          <strong className="stat-value">{summary.lowScoringCount}</strong>
        </div>
        <div className="stat-card">
          <span className="stat-label">New Issues created</span>
          <strong className="stat-value">{summary.newIssuesCreated}</strong>
        </div>
      </div>

      <section className="panel settings-card">
        <h3>Self-evaluation dimension trends</h3>
        <ul className="trend-list" aria-label="Dimension trends">
          {dimensions.map((dimension) => (
            <li key={dimension} className="trend-row">
              <span className="trend-label">{dimension}</span>
              <span
                className="trend-bar"
                role="meter"
                aria-valuenow={summary.dimensionTrends[dimension]}
                aria-valuemin={0}
                aria-valuemax={10}
                aria-label={`${dimension} average`}
              >
                <span className="trend-fill" style={{ width: `${summary.dimensionTrends[dimension] * 10}%` }} />
              </span>
              <span className="trend-value">{summary.dimensionTrends[dimension].toFixed(1)} / 10</span>
            </li>
          ))}
        </ul>
      </section>
    </section>
  );
}
