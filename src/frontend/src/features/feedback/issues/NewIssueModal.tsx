import { useState } from "react";

const categories: { key: string; label: string; fields: string[] }[] = [
  { key: "problem_profile", label: "Problem Profile", fields: ["problem_description", "observed_symptoms", "problem_determination_method", "special_environment", "dependencies"] },
  { key: "cause_scope", label: "Cause & Scope", fields: ["suspected_cause", "confirmed_cause", "affected_version", "impact", "missing_information"] },
  { key: "resolution", label: "Resolution", fields: ["solution", "workaround", "verification", "fixed_version", "decision"] },
];

export function NewIssueModal({
  sourceQuery = "app crashes on startup",
  onClose,
}: {
  sourceQuery?: string;
  onClose?: () => void;
}) {
  const [fields, setFields] = useState<Record<string, string>>({});
  const [createdId, setCreatedId] = useState<string | null>(null);

  function setField(name: string, value: string) {
    setFields((current) => ({ ...current, [name]: value }));
  }

  function create() {
    // Document type is fixed to "Issue"; no type/severity/status/source fields are collected.
    setCreatedId(`ISSUE-${Math.floor(Math.random() * 9000 + 1000)}`);
  }

  return (
    <div className="modal" role="dialog" aria-label="Create New Issue">
      <header className="modal-header">
        <h3>Create New Issue</h3>
        <button type="button" aria-label="Close" onClick={onClose}>
          ×
        </button>
      </header>

      <p className="muted">
        Document type: <strong>Issue</strong> · source query: {sourceQuery}
      </p>

      {categories.map((category) => (
        <fieldset key={category.key} className="issue-category">
          <legend>{category.label}</legend>
          {category.fields.map((name) => (
            <label key={name}>
              {name}
              <input value={fields[name] ?? ""} onChange={(event) => setField(name, event.target.value)} />
            </label>
          ))}
        </fieldset>
      ))}

      <div className="auth-actions end">
        <button type="button" onClick={onClose}>
          Cancel
        </button>
        <button className="primary-button" type="button" onClick={create}>
          Create Issue
        </button>
      </div>

      {createdId ? (
        <div className="callout success" role="status">
          New Issue created: <strong>{createdId}</strong>. It is available in Feedback History.
        </div>
      ) : null}
    </div>
  );
}
