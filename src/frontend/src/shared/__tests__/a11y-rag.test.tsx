import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { ALL_RAG_FIELDS, RAG_CATEGORIES, RagFieldCoverage } from "../rag-fields/RagFieldCoverage";

describe("Shared RAG field coverage (accessibility + consistency)", () => {
  it("renders all 15 fields in the three fixed categories, in canonical order", () => {
    render(<RagFieldCoverage covered={["problem_description", "solution"]} />);

    const region = within(screen.getByLabelText("RAG field coverage"));
    // Three categories in fixed order.
    const headings = region.getAllByRole("heading", { level: 5 }).map((node) => node.textContent);
    expect(headings).toEqual(["Problem Profile", "Cause & Scope", "Resolution"]);

    // 15 fields total in canonical order.
    const items = region.getAllByRole("listitem").map((node) => node.querySelector(".field-name")?.textContent);
    expect(items).toEqual(ALL_RAG_FIELDS);
    expect(ALL_RAG_FIELDS).toHaveLength(15);
  });

  it("conveys covered/missing status by text, not colour alone", () => {
    render(<RagFieldCoverage covered={["problem_description"]} />);
    const region = within(screen.getByLabelText("RAG field coverage"));

    // Each field carries a textual status.
    const statuses = region.getAllByText(/^(covered|missing)$/);
    expect(statuses).toHaveLength(15);
    expect(region.getAllByText("covered")).toHaveLength(1);
    expect(region.getAllByText("missing")).toHaveLength(14);
  });

  it("labels each category region for assistive technology", () => {
    render(<RagFieldCoverage covered={[]} ariaLabel="Answer field coverage" />);
    expect(screen.getByLabelText("Answer field coverage")).toBeInTheDocument();
    for (const category of RAG_CATEGORIES) {
      expect(screen.getByLabelText(category.label)).toBeInTheDocument();
    }
  });
});
