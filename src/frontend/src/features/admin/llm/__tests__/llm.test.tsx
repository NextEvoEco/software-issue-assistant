import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { LLMSettingsScreen } from "../LLMSettingsScreen";

const admin = { id: "admin-1", email: "wei.chen@example.com", role: "admin" as const };

describe("LLM settings screen", () => {
  it("renders admin-only generation and embedding model configuration", async () => {
    render(<LLMSettingsScreen user={admin} />);

    expect(screen.getByRole("heading", { name: "LLM Settings" })).toBeInTheDocument();
    expect(screen.getByText("Admin only")).toBeInTheDocument();
    expect(screen.getByRole("tablist", { name: "Generation model provider" })).toBeInTheDocument();
    expect(screen.getByRole("tablist", { name: "Embedding model provider" })).toBeInTheDocument();

    const generationTabs = screen.getByRole("tablist", { name: "Generation model provider" });
    for (const provider of ["OpenAI", "Claude", "Ollama"]) {
      expect(within(generationTabs).getByRole("tab", { name: provider })).toBeInTheDocument();
    }

    await userEvent.click(within(generationTabs).getByRole("tab", { name: "Claude" }));
    expect(screen.getByLabelText("Generation active model")).toHaveValue("claude-3-5-sonnet");
  });

  it("keeps secrets masked and separates save from test connection", async () => {
    render(<LLMSettingsScreen user={admin} />);

    expect(screen.getAllByDisplayValue("Configured via .env")).toHaveLength(3);
    expect(screen.getByText(/never shown as plaintext/)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Test connection" })).toBeInTheDocument();

    await userEvent.click(screen.getByRole("button", { name: "Save configuration" }));
    expect(screen.getByText("Configuration saved. Connection testing remains separate.")).toBeInTheDocument();
  });

  it("shows model-list source categories and admin-maintained entries", async () => {
    render(<LLMSettingsScreen user={admin} />);

    expect(screen.getByText("Static defaults")).toBeInTheDocument();
    expect(screen.getByText("Admin-maintained entries")).toBeInTheDocument();
    expect(screen.getByText("Provider discovery")).toBeInTheDocument();
    expect(screen.getByText("Ollama local discovery")).toBeInTheDocument();

    await userEvent.type(screen.getByLabelText("Add generation model"), "custom-generation-model");
    await userEvent.click(screen.getByRole("button", { name: "Add" }));
    expect(screen.getAllByText("custom-generation-model")).toHaveLength(2);
  });
});
