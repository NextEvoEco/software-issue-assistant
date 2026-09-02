import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { IssueTraceChatScreen } from "../IssueTraceChatScreen";

describe("Structured Problem Trace answer", () => {
  it("renders a 15-field answer with confidence band and expandable trace", async () => {
    render(<IssueTraceChatScreen />);

    await userEvent.type(
      screen.getByLabelText("Your question"),
      "app crashes on startup when the config file is missing",
    );
    await userEvent.click(screen.getByRole("button", { name: "Send" }));

    const answer = within(screen.getByLabelText("Problem Trace answer"));
    // Confidence shown as text + band (not colour alone).
    expect(answer.getByText(/Confidence 86% · high/)).toBeInTheDocument();
    // 15 fields across the three categories.
    expect(within(answer.getByLabelText("Answer field coverage")).getAllByRole("listitem")).toHaveLength(15);
    expect(answer.getAllByText("covered").length).toBeGreaterThan(0);
    expect(answer.getAllByText("missing").length).toBeGreaterThan(0);

    // Inline trace toggles.
    await userEvent.click(answer.getByRole("button", { name: "Show full trace" }));
    const trace = within(answer.getByLabelText("Inline trace"));
    expect(trace.getByText(/similarity 0.88/)).toBeInTheDocument();
  });
});
