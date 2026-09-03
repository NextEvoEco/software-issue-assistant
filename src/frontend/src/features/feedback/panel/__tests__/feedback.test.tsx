import "@testing-library/jest-dom/vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { FeedbackPanel } from "../FeedbackPanel";

describe("Feedback panel", () => {
  it("keeps Submit disabled until a rating is selected and converts to 10-point", async () => {
    render(<FeedbackPanel />);

    const submit = screen.getByRole("button", { name: "Submit Feedback" });
    expect(submit).toBeDisabled();

    await userEvent.click(screen.getByRole("radio", { name: "4.5 stars" }));
    expect(screen.getByText(/4.5 \/ 5 stars \(9 \/ 10\)/)).toBeInTheDocument();
    expect(submit).toBeEnabled();

    await userEvent.click(submit);
    expect(screen.getByText(/Feedback submitted \(9 \/ 10\)/)).toBeInTheDocument();
  });

  it("supports multiple quick tags and an optional comment", async () => {
    render(<FeedbackPanel />);

    await userEvent.click(screen.getByLabelText("relevant"));
    await userEvent.click(screen.getByLabelText("actionable"));
    expect(screen.getByLabelText("relevant")).toBeChecked();
    expect(screen.getByLabelText("actionable")).toBeChecked();

    await userEvent.type(screen.getByLabelText("Comment (optional)"), "Helpful answer");
    expect(screen.getByLabelText("Comment (optional)")).toHaveValue("Helpful answer");
  });
});
