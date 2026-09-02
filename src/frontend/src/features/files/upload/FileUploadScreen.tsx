import { useState } from "react";

type DocumentType =
  | "ticket"
  | "log"
  | "wiki"
  | "meeting_notes"
  | "bug_report"
  | "changelog"
  | "issue"
  | "other";

type Stage = "uploading" | "parsing" | "indexing" | "ready" | "error" | "cancelled";

interface QueueItem {
  id: string;
  filename: string;
  sizeLabel: string;
  documentType: DocumentType;
  stage: Stage;
  progress: number;
  parsedFields?: number;
  error?: string;
}

const documentTypes: { value: DocumentType; label: string }[] = [
  { value: "ticket", label: "Ticket" },
  { value: "log", label: "Log" },
  { value: "wiki", label: "Wiki" },
  { value: "meeting_notes", label: "Meeting Notes" },
  { value: "bug_report", label: "Bug Report" },
  { value: "changelog", label: "Changelog" },
  { value: "issue", label: "Issue" },
  { value: "other", label: "Other" },
];

const supportedExtensions = [".md", ".txt", ".pdf", ".docx"];
const maxBytes = 20 * 1024 * 1024;

const ragCategories: { key: string; label: string; fields: { name: string; covered: boolean }[] }[] = [
  {
    key: "problem_profile",
    label: "Problem Profile",
    fields: [
      { name: "problem_description", covered: true },
      { name: "observed_symptoms", covered: true },
      { name: "problem_determination_method", covered: false },
      { name: "special_environment", covered: false },
      { name: "dependencies", covered: false },
    ],
  },
  {
    key: "cause_scope",
    label: "Cause & Scope",
    fields: [
      { name: "suspected_cause", covered: false },
      { name: "confirmed_cause", covered: false },
      { name: "affected_version", covered: true },
      { name: "impact", covered: false },
      { name: "missing_information", covered: false },
    ],
  },
  {
    key: "resolution",
    label: "Resolution",
    fields: [
      { name: "solution", covered: true },
      { name: "workaround", covered: false },
      { name: "verification", covered: true },
      { name: "fixed_version", covered: false },
      { name: "decision", covered: false },
    ],
  },
];

export function FileUploadScreen({ blocked = false }: { blocked?: boolean }) {
  const [documentType, setDocumentType] = useState<DocumentType>("ticket");
  const [filename, setFilename] = useState("incident.md");
  const [sizeBytes, setSizeBytes] = useState("2048");
  const [queue, setQueue] = useState<QueueItem[]>([
    {
      id: "seed-1",
      filename: "release-notes.md",
      sizeLabel: "12 KB",
      documentType: "changelog",
      stage: "ready",
      progress: 100,
      parsedFields: 7,
    },
  ]);
  const [error, setError] = useState<string | null>(null);
  const [expanded, setExpanded] = useState<string | null>(null);

  function upload() {
    setError(null);
    if (blocked) {
      setError("Upload is blocked because there is no valid LLM configuration. Contact an administrator.");
      return;
    }
    const extension = filename.slice(filename.lastIndexOf(".")).toLowerCase();
    if (!supportedExtensions.includes(extension)) {
      setError(`Unsupported file type '${extension}'. Allowed: Markdown, TXT, PDF, DOCX.`);
      return;
    }
    const size = Number(sizeBytes);
    if (size > maxBytes) {
      setError("File exceeds the 20 MB size limit.");
      return;
    }
    setQueue((current) => [
      ...current,
      {
        id: `item-${current.length + 1}`,
        filename,
        sizeLabel: `${Math.round(size / 1024)} KB`,
        documentType,
        stage: "uploading",
        progress: 10,
      },
    ]);
  }

  function cancel(id: string) {
    setQueue((current) =>
      current.map((item) =>
        item.id === id && ["uploading", "parsing", "indexing"].includes(item.stage)
          ? { ...item, stage: "cancelled" }
          : item,
      ),
    );
  }

  return (
    <section className="upload-screen" aria-labelledby="upload-title">
      <header className="settings-hero">
        <div>
          <h2 id="upload-title">Upload documents</h2>
          <p>Upload support documents to build Problem Trace evidence.</p>
        </div>
      </header>

      {blocked ? (
        <div className="callout error" role="alert">
          Uploads are blocked until an administrator completes the LLM configuration.
        </div>
      ) : null}

      <section className="panel settings-card">
        <div className="dropzone" aria-label="Drag and drop or choose files">
          <p>Drag &amp; drop files here, or choose files.</p>
          <div className="settings-grid">
            <label>
              File name
              <input value={filename} onChange={(event) => setFilename(event.target.value)} />
            </label>
            <label>
              Size (bytes)
              <input value={sizeBytes} onChange={(event) => setSizeBytes(event.target.value)} />
            </label>
            <label>
              Document type
              <select value={documentType} onChange={(event) => setDocumentType(event.target.value as DocumentType)}>
                {documentTypes.map((type) => (
                  <option key={type.value} value={type.value}>
                    {type.label}
                  </option>
                ))}
              </select>
            </label>
          </div>
          <div className="auth-actions end">
            <button className="primary-button" type="button" onClick={upload}>
              Upload
            </button>
          </div>
          {error ? (
            <div className="callout error" role="alert">
              {error}
            </div>
          ) : null}
        </div>
      </section>

      <section className="panel settings-card">
        <h3>Upload queue</h3>
        <table className="data-table">
          <thead>
            <tr>
              <th>File</th>
              <th>Type</th>
              <th>Stage</th>
              <th>Progress</th>
              <th>Operations</th>
            </tr>
          </thead>
          <tbody>
            {queue.map((item) => (
              <tr key={item.id}>
                <td>{item.filename}</td>
                <td>{item.documentType}</td>
                <td>
                  <span className={item.stage === "error" ? "tag tag-red" : "tag tag-blue"}>{item.stage}</span>
                </td>
                <td>
                  {item.stage === "ready" ? `Ready for Search · ${item.parsedFields ?? 0} / 15 fields parsed` : `${item.progress}%`}
                </td>
                <td>
                  {["uploading", "parsing", "indexing"].includes(item.stage) ? (
                    <button type="button" onClick={() => cancel(item.id)}>
                      Cancel
                    </button>
                  ) : item.stage === "ready" ? (
                    <button type="button" onClick={() => setExpanded(expanded === item.id ? null : item.id)}>
                      {expanded === item.id ? "Hide fields" : "Show fields"}
                    </button>
                  ) : (
                    <span className="muted">—</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>

        {expanded ? (
          <div className="rag-coverage" aria-label="RAG field coverage">
            <h4>RAG field coverage</h4>
            {ragCategories.map((category) => (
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
        ) : null}
      </section>
    </section>
  );
}
