---
meta:
  type: evidence
  id: "o00-t16-retrieval-matching"
  title: "Retrieval & matching"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 16:25-16:45 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t16-retrieval-matching.md"
  execution_boundary: "docs/workflow/boundaries/o00-t16-retrieval-matching.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/issue_trace_chat.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Retrieval & matching

---

## 1. Summary

Implemented and verified the `t16` retrieval boundary (stage `S09`). The RetrievalService embeds the
query (question + clarification context) with the same embedder `t13` uses to index, queries the
shared vector store, and returns relevance-ranked evidence chunks that retain source file / chunk /
field references and a similarity score. An optional minimum-similarity threshold filters results.
Answer assembly (`t17`) consumes these results. The application wires one shared vector store so
retrieval finds exactly what the processing pipeline indexed.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/search/retrieval.py` | created | RetrievalService: embed query, query vector store, rank, threshold, source refs. |
| `src/backend/search/router.py` | modified | Added `/api/search/retrieve`. |
| `src/backend/search/__init__.py` | modified | Exported RetrievalService. |
| `src/backend/app/main.py` | modified | Shared ChromaVectorStore across ProcessingService and RetrievalService. |
| `src/backend/tests/test_retrieval.py` | created | Ranked-results-with-source/similarity and threshold-filter tests. |

---

## 3. Behavior Added

* `POST /api/search/retrieve` embeds the query, queries the vector store, and returns chunks with
  `chunk_id`, `source_file_id`, `field_name`, `text`, and `similarity`.
* Results are ranked by descending similarity; a `min_similarity` threshold filters them.
* Retrieval and processing share one vector store instance (wired in `create_app`), so retrieval
  returns exactly the evidence `t13` indexed, preserving traceability (`BA-TRACE-001`).

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Retrieval uses the current question plus provided clarification context. | PASS | Query string (question + context) is embedded and matched. |
| Retrieved chunks include source attribution and similarity information. | PASS | `test_retrieval_returns_ranked_chunks_with_source_and_similarity`. |
| Results are relevance-ranked; optional thresholds apply. | PASS | Descending sort asserted; `test_min_similarity_threshold_filters_results`. |

### Test Output

```text
cd src/backend && pytest tests/test_retrieval.py
2 passed

cd src/backend && pytest
55 passed
```

---

## 5. Known Limitations

* Embedding uses the deterministic hashing placeholder shared with `t13`; a real embedding model
  (via the AI adapter) replaces it when a provider is configured. Similarity magnitudes are
  placeholder-scaled but ordering is meaningful.
* Structured answer assembly, confidence banding, and inline trace presentation are `t17`; this task
  provides the ranked evidence input only.

---

## 6. Next Suggested Task

**Next task:** stage `S10` (`t17` structured answer, confidence & trace) from
`docs/workflow/tasks/o00/plan.md`.
