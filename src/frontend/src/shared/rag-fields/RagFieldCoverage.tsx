// Canonical 15 Problem Trace RAG fields in the three fixed categories (NFR-USE-001).
// Every surface (Upload Ready, File Detail, Search Answer, New Issue, Feedback History) renders
// coverage through this component so the category order and covered/missing semantics are identical.
export const RAG_CATEGORIES: { key: string; label: string; fields: string[] }[] = [
  {
    key: "problem_profile",
    label: "Problem Profile",
    fields: ["problem_description", "observed_symptoms", "problem_determination_method", "special_environment", "dependencies"],
  },
  {
    key: "cause_scope",
    label: "Cause & Scope",
    fields: ["suspected_cause", "confirmed_cause", "affected_version", "impact", "missing_information"],
  },
  {
    key: "resolution",
    label: "Resolution",
    fields: ["solution", "workaround", "verification", "fixed_version", "decision"],
  },
];

export const ALL_RAG_FIELDS = RAG_CATEGORIES.flatMap((category) => category.fields);

export function RagFieldCoverage({
  covered,
  ariaLabel = "RAG field coverage",
}: {
  covered: string[];
  ariaLabel?: string;
}) {
  const coveredSet = new Set(covered);
  return (
    <div className="rag-coverage" aria-label={ariaLabel}>
      {RAG_CATEGORIES.map((category) => (
        <section key={category.key} className="rag-category" aria-label={category.label}>
          <h5>{category.label}</h5>
          <ul className="rag-fields">
            {category.fields.map((name) => {
              const isCovered = coveredSet.has(name);
              return (
                <li key={name} className={isCovered ? "field covered" : "field missing"}>
                  {/* Status is conveyed by icon + text, never by colour alone (NFR-USE-002). */}
                  <span className="field-icon" aria-hidden="true">
                    {isCovered ? "●" : "○"}
                  </span>{" "}
                  <span className="field-name">{name}</span>{" "}
                  <span className="field-status">{isCovered ? "covered" : "missing"}</span>
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
