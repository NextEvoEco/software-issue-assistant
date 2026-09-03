import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { NewIssueModal } from "../NewIssueModal";
import { FeedbackHistoryScreen } from "../FeedbackHistoryScreen";

describe("New Issue modal", () => {
  it("collects the 15 RAG fields in three categories and confirms with an ID", async () => {
    render(<NewIssueModal />);

    expect(screen.getByRole("dialog", { name: "Create New Issue" })).toBeInTheDocument();
    expect(screen.getByText(/Document type:/)).toHaveTextContent("Issue");
    // 15 field inputs across three categories; no type/severity/status/source fields.
    expect(screen.getByRole("group", { name: "Problem Profile" })).toBeInTheDocument();
    expect(screen.getByRole("group", { name: "Cause & Scope" })).toBeInTheDocument();
    expect(screen.getByRole("group", { name: "Resolution" })).toBeInTheDocument();
    expect(screen.getByLabelText("solution")).toBeInTheDocument();
    expect(screen.queryByLabelText("severity")).not.toBeInTheDocument();

    await userEvent.type(screen.getByLabelText("solution"), "Guard the missing config key");
    await userEvent.click(screen.getByRole("button", { name: "Create Issue" }));
    expect(screen.getByRole("status")).toHaveTextContent(/New Issue created: ISSUE-/);
  });
});

describe("Feedback History screen", () => {
  it("lists New Issue records with summary and filters", async () => {
    render(<FeedbackHistoryScreen />);

    const summary = within(screen.getByRole("group", { name: "Feedback history summary" }));
    expect(summary.getByText("Open").parentElement).toHaveTextContent("1");
    expect(summary.getByText("Fields captured").parentElement).toHaveTextContent("15");

    const list = within(screen.getByRole("region", { name: "Issue list" }));
    expect(list.getByText("ISSUE-2043")).toBeInTheDocument();

    await userEvent.selectOptions(screen.getByLabelText("Status"), "enriched");
    expect(list.queryByText("ISSUE-2043")).not.toBeInTheDocument();
    expect(list.getByText("ISSUE-2044")).toBeInTheDocument();
  });
});
