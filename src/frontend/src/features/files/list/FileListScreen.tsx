import { useMemo, useState } from "react";

interface RagField {
  name: string;
  covered: boolean;
}

interface FileRecord {
  id: string;
  filename: string;
  documentType: string;
  sizeLabel: string;
  stage: string;
  parsedFields: number;
  coverage: { category: string; label: string; fields: RagField[] }[];
}

function coverage(seed: Record<string, boolean>): FileRecord["coverage"] {
  const categories: { key: string; label: string; fields: string[] }[] = [
    { key: "problem_profile", label: "Problem Profile", fields: ["problem_description", "observed_symptoms", "problem_determination_method", "special_environment", "dependencies"] },
    { key: "cause_scope", label: "Cause & Scope", fields: ["suspected_cause", "confirmed_cause", "affected_version", "impact", "missing_information"] },
    { key: "resolution", label: "Resolution", fields: ["solution", "workaround", "verification", "fixed_version", "decision"] },
  ];
  return categories.map((category) => ({
    category: category.key,
    label: category.label,
    fields: category.fields.map((name) => ({ name, covered: Boolean(seed[name]) })),
  }));
}

const seedFiles: FileRecord[] = [
  {
    id: "file-1",
    filename: "incident-2043.md",
    documentType: "ticket",
    sizeLabel: "8 KB",
    stage: "ready",
    parsedFields: 3,
    coverage: coverage({ problem_description: true, solution: true, affected_version: true }),
  },
  {
    id: "file-2",
    filename: "release-notes.md",
    documentType: "changelog",
    sizeLabel: "12 KB",
    stage: "ready",
    parsedFields: 2,
    coverage: coverage({ fixed_version: true, decision: true }),
  },
];

export function FileListScreen() {
  const [files, setFiles] = useState<FileRecord[]>(seedFiles);
  const [selectedId, setSelectedId] = useState<string | null>(seedFiles[0].id);
  const [query, setQuery] = useState("");
  const [typeFilter, setTypeFilter] = useState("all");
  const [pendingDelete, setPendingDelete] = useState<string | null>(null);

  const visible = files.filter((file) => {
    if (query && !file.filename.toLowerCase().includes(query.toLowerCase())) {
      return false;
    }
    if (typeFilter !== "all" && file.documentType !== typeFilter) {
      return false;
    }
    return true;
  });

  const selected = useMemo(() => files.find((file) => file.id === selectedId) ?? null, [files, selectedId]);

  function confirmDelete() {
    if (!pendingDelete) {
      return;
    }
    setFiles((current) => current.filter((file) => file.id !== pendingDelete));
    setSelectedId((current) => (current === pendingDelete ? null : current));
    setPendingDelete(null);
  }

  return (
    <section className="file-list-screen" aria-labelledby="files-title">
      <header className="settings-hero">
        <div>
          <h2 id="files-title">Files</h2>
          <p>Browse uploaded documents and inspect Problem Trace coverage.</p>
        </div>
      </header>

      <div className="split-layout">
        <section className="panel settings-card" aria-label="File list">
          <div className="filter-row">
            <label>
              Search
              <input value={query} onChange={(event) => setQuery(event.target.value)} />
            </label>
            <label>
              Document type
              <select value={typeFilter} onChange={(event) => setTypeFilter(event.target.value)}>
                <option value="all">All types</option>
                <option value="ticket">Ticket</option>
                <option value="changelog">Changelog</option>
              </select>
            </label>
          </div>
          <ul className="file-rows">
            {visible.map((file) => (
              <li key={file.id}>
                <button
                  type="button"
                  className={file.id === selectedId ? "file-row active" : "file-row"}
                  onClick={() => setSelectedId(file.id)}
                >
                  <strong>{file.filename}</strong>
                  <span className="muted">
                    {file.documentType} · {file.sizeLabel} · {file.parsedFields} / 15 fields
                  </span>
                </button>
              </li>
            ))}
          </ul>
        </section>

        <aside className="panel settings-card" aria-label="File detail">
          {selected ? (
            <div>
              <h3>{selected.filename}</h3>
              <p className="muted">
                {selected.documentType} · {selected.sizeLabel} · {selected.stage}
              </p>

              <h4>RAG field coverage</h4>
              <div className="rag-coverage" aria-label="RAG field coverage">
                {selected.coverage.map((category) => (
                  <div key={category.category} className="rag-category">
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

              <div className="auth-actions end">
                <button type="button" className="danger" onClick={() => setPendingDelete(selected.id)}>
                  Delete file
                </button>
              </div>

              {pendingDelete === selected.id ? (
                <div className="callout warn" role="alertdialog" aria-label="Confirm delete">
                  <p>Delete {selected.filename}? It can be recovered within 30 days.</p>
                  <div className="auth-actions end">
                    <button type="button" onClick={() => setPendingDelete(null)}>
                      Cancel
                    </button>
                    <button type="button" className="danger" onClick={confirmDelete}>
                      Confirm delete
                    </button>
                  </div>
                </div>
              ) : null}
            </div>
          ) : (
            <p className="muted">Select a file to view its details.</p>
          )}
        </aside>
      </div>
    </section>
  );
}
