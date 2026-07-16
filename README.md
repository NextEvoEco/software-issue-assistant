# Software Issue Assistant

**An AI assistant concept for helping support engineers turn scattered issue documents into diagnosed, evidence-backed solutions.**

Built on the **Problem Trace** methodology and intended to be implemented with retrieval-augmented generation (RAG).

---

## What This Is

When a customer reports "the dashboard got slower after the upgrade," the answer is rarely in one document. It is usually scattered across a ticket, a meeting note, a changelog, a bug report, and someone's memory of a similar case two years ago.

Software Issue Assistant is a problem-centric support assistant concept. You describe a problem; the system determines what kind of problem it is, retrieves evidence from your own documents, and returns a structured answer: symptoms, diagnosis method, cause, workaround, solution, verification, and missing information, with every field traced back to its source.

It is **not** a generic knowledge base and **not** a chatbot that only summarizes documents. It is built around one conviction:

> In technical support, the valuable knowledge is not the document.
> It is the reasoning trace: how the problem was diagnosed, what evidence supported it, and how the fix was verified.

---

## Who It Is For

Engineers whose daily work is answering "what is this problem and how do we fix it":

- Field Application Engineer (FAE)
- Customer Technical Support (CTS)
- Technical Support Engineer
- Solution Engineer
- Product Support Engineer
- Customer Success Engineer

---

## Three Layers

| Layer | Name | What it is |
| --- | --- | --- |
| Application | **Software Issue Assistant** | The consultation workflow support engineers interact with |
| Methodology | **Problem Trace** | Problems as first-class entities; documents as evidence; diagnosis reasoning preserved |
| Implementation | **RAG** | Fragment extraction, embedding, weighted retrieval, cited generation |

RAG is the plumbing. Problem Trace is the contribution.

---

## Problem Trace Methodology

### The Shift

Traditional RAG asks:

> "What documents are similar?"

Problem Trace asks:

> "What problem is this?"
> "How was it diagnosed?"
> "What evidence supports the diagnosis?"
> "What workaround or solution exists?"
> "How was the solution verified?"

### Comparison

| Traditional RAG | Problem Trace |
| --- | --- |
| Retrieve documents | Retrieve problem evidence |
| Similarity search | Problem determination first |
| Summarize documents | Diagnose problems |
| Answer | Problem Trace answer |
| Optional citation | Evidence required |
| Knowledge-centric | Problem-centric |

### Problem Trace Fragments

Any document, whether a ticket, a wiki page, a log, or a meeting note, may contain partial evidence about a problem. The system extracts that evidence into structured **Problem Trace Fragments** before indexing:

- `problem_description`
- `observed_symptoms`
- `problem_determination_method`
- `special_environment`
- `dependencies`
- `suspected_cause`
- `confirmed_cause`
- `solution`
- `workaround`
- `verification`
- `affected_version`
- `fixed_version`
- `impact`
- `decision`
- `missing_information`

### Problem Determination

Most systems store *what happened* and *how it was fixed*. Problem Trace also preserves:

- how the problem was diagnosed
- how similar problems were distinguished from each other
- what evidence supported the diagnosis
- what assumptions were ruled out

This is the part of support knowledge that normally lives only in senior engineers' heads and leaves when they do.

---

## How a Consultation Works

```text
User Question
    -> Problem Determination   (what kind of problem is this? what evidence fields are needed?)
    -> Fragment Retrieval      (weighted retrieval across indexed evidence)
    -> Evidence Assembly       (cross-document aggregation, per-field source attribution)
    -> Problem Trace Answer    (structured, cited, with confidence)
```

If the question lacks enough context to determine the problem, the assistant should not guess. It should ask a clarifying follow-up question first.

### Example

> **User:** Why did dashboard performance become slower after the upgrade?

The assistant retrieves evidence from a customer ticket, meeting records, an architecture wiki page, a bug report, and a changelog, then returns:

```text
Problem Summary
Observed Symptoms
Problem Determination Method
Possible / Confirmed Cause
Dependencies
Solution / Workaround
Verification
Affected / Fixed Version
Supporting Evidence
Missing Information
```

Each section includes source attribution and confidence. If information is missing, the answer says so explicitly instead of filling the gap with plausible text.

---

## Document Processing

```text
Any Document -> AI Problem Trace Analysis -> Problem Trace Fragments -> Retrieval Index
```

Typical evidence sources include:

- customer tickets
- manuals
- meeting notes
- wiki pages
- bug reports
- changelogs
- logs
- reports

---

## Versioned Capability Roadmap

The following milestones describe the intended product evolution:

### v1 - Basic RAG

- Document upload and file management
- Embedding build
- Search with source citation
- Simple web UI

### v2 - Problem Trace RAG

- AI analyzes any document as problem evidence
- Problem Trace Fragment extraction
- Problem-oriented retrieval
- Unified Problem Trace answer with required evidence citation

### v3 - Problem Trace Acquisition

- Interactive clarification before retrieval when context is incomplete
- Automatic document decomposition with per-field confidence
- Cross-document field aggregation
- Chat-style consultation UI

### v4 - Knowledge Feedback

- Weighted ranking that combines similarity, field importance, source importance, and confidence
- Answer self-evaluation across relevance, accuracy, completeness, traceability, and actionability
- User feedback collection
- Structured issue capture from unsatisfying answers

---

## Architecture Direction

```text
+------------------------------------------------------+
|                    Web UI (planned)                  |
+---------------------------+--------------------------+
                            |
+---------------------------v--------------------------+
|                  API Layer (planned)                 |
+---------------------------+--------------------------+
                            |
        +-------------------+-------------------+
        |                                       |
+-------v--------+                     +--------v---------+
| Ingestion      |                     | Consultation     |
| Parsing        |                     | Problem          |
| Fragment       |                     | Determination    |
| Extraction     |                     | Retrieval        |
| Confidence     |                     | Answer Assembly  |
| Scoring        |                     | Evaluation       |
+-------+--------+                     +--------+---------+
        |                                       |
+-------v---------------------------------------v--------+
|             Storage / Vector Index (planned)           |
+--------------------------------------------------------+
```

Planned stack:

- FastAPI for backend APIs
- Next.js / React / TypeScript for frontend
- PostgreSQL plus vector storage
- Configurable LLM provider

---

## Repository Status

This repository currently contains project documentation only:

- [README.md](/D:/Develop/workspace/software-issue-assistant/README.md)
- [LICENSE](/D:/Develop/workspace/software-issue-assistant/LICENSE)

Code, sample data, environment files, and runnable application scaffolding are not present in the current repository snapshot.

---

## Getting Started

There is no runnable application in the current repository snapshot yet, so there are no verified setup steps at this time.

If this repository later gains source code, this section should be updated with:

- verified prerequisites
- environment configuration steps
- local run commands
- sample data or demo workflow instructions

---

## Principles

This project prioritizes:

- problem understanding over document similarity
- problem determination as an explicit, preserved step
- evidence and traceability so every claim cites its source
- explainability so the reasoning path is visible
- workaround and solution reuse
- honest gaps so missing information is reported, not glossed over

This project intentionally avoids:

- black-box answers
- hidden reasoning
- autonomous decision making without evidence
- over-engineering
- generic knowledge management detached from diagnosis work

---

## Current Status

Current repository state on July 16, 2026:

- concept and methodology write-up available
- license file present
- implementation not yet included in this repository snapshot

Candidate future directions:

- retrieval weight configuration informed by production usage
- lifecycle-driven ranking using signals such as confirmation, reuse count, and success rate
- integration adapters for existing ticket systems such as Jira or Zendesk

---

## Research Context

Software Issue Assistant is presented here as a reference concept for a problem-centric, evidence-governed retrieval approach. The underlying ideas include evidence as a first-class artifact, explicit determination before answering, and traceable reasoning.

- ORCID: [0009-0006-8847-4703](https://orcid.org/0009-0006-8847-4703)

---

## Commercial Use & Collaboration

Software Issue Assistant is described here as an open-source reference concept. The Problem Trace schema and methodology are intended to extend to production-grade issue knowledge systems, team knowledge bases, support deflection workflows, and ITSM known-error integration.

For licensing, integration, or research collaboration inquiries:
**Spark Tsai** | spark.tsai@gmail.com | [LinkedIn](https://www.linkedin.com/in/spark-tsai)

---

## Contributing

Contributions, ideas, and discussions are welcome.

At the moment, the most helpful contributions are likely to be:

- refining the Problem Trace methodology
- improving the documentation
- adding implementation scaffolding and verified setup instructions

---

## License

MIT
