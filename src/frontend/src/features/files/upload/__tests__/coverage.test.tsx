import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { FileUploadScreen } from "../FileUploadScreen";

describe("RAG field coverage display", () => {
  it("shows 15 fields in three categories with covered/missing status for a ready file", async () => {
    render(<FileUploadScreen />);

    // The seeded ready item exposes a Show fields control.
    await userEvent.click(screen.getByRole("button", { name: "Show fields" }));

    const coverage = within(screen.getByLabelText("RAG field coverage"));
    expect(coverage.getByRole("heading", { name: "Problem Profile" })).toBeInTheDocument();
    expect(coverage.getByRole("heading", { name: "Cause & Scope" })).toBeInTheDocument();
    expect(coverage.getByRole("heading", { name: "Resolution" })).toBeInTheDocument();

    // Status is conveyed by text, not color alone.
    expect(coverage.getAllByText("covered").length).toBeGreaterThan(0);
    expect(coverage.getAllByText("missing").length).toBeGreaterThan(0);
    // 15 fields total.
    expect(coverage.getAllByRole("listitem")).toHaveLength(15);
  });
});
