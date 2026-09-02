import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { IssueTraceChatScreen } from "../IssueTraceChatScreen";

describe("Issue trace chat screen", () => {
  it("asks clarification for a thin question and keeps conversation history", async () => {
    render(<IssueTraceChatScreen />);

    await userEvent.type(screen.getByLabelText("Your question"), "app crashes");
    await userEvent.click(screen.getByRole("button", { name: "Send" }));

    const history = screen.getByRole("list", { name: "Conversation history" });
    expect(within(history).getByText("app crashes")).toBeInTheDocument();
    expect(within(history).getByText("Please clarify:")).toBeInTheDocument();
  });

  it("skips clarification and proceeds to retrieval", async () => {
    render(<IssueTraceChatScreen />);

    await userEvent.type(screen.getByLabelText("Your question"), "app crashes");
    await userEvent.click(screen.getByRole("button", { name: "Skip clarification" }));

    expect(screen.getByText(/Ready for retrieval/)).toBeInTheDocument();
  });

  it("shows a blocked state when there is no valid LLM configuration", () => {
    render(<IssueTraceChatScreen blocked />);
    expect(screen.getByRole("alert")).toHaveTextContent("Search is blocked");
  });
});
