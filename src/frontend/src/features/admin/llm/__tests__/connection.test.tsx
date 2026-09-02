import "@testing-library/jest-dom/vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { LLMSettingsScreen } from "../LLMSettingsScreen";

const admin = { id: "admin-1", email: "wei.chen@example.com", role: "admin" as const };

describe("LLM connection & blocking UI", () => {
  it("runs a diagnostic-only test connection separate from saved configuration", async () => {
    render(<LLMSettingsScreen user={admin} />);

    await userEvent.click(screen.getByRole("button", { name: "Test connection" }));

    expect(screen.getByText(/diagnostic only, not saved as a configuration state/)).toBeInTheDocument();
    // Test connection does not claim to save or verify configuration.
    expect(screen.queryByText("Configuration saved. Connection testing remains separate.")).not.toBeInTheDocument();
  });

  it("explains the blocked/unblocked determination basis and shows workflow status", () => {
    render(<LLMSettingsScreen user={admin} />);

    expect(screen.getByRole("heading", { name: "Workflow status" })).toBeInTheDocument();
    expect(screen.getByText(/Ready — upload and search enabled/)).toBeInTheDocument();
    expect(screen.getByText(/latest runtime connection state/)).toBeInTheDocument();
    expect(screen.getByText(/not by a past test-connection result/)).toBeInTheDocument();
  });
});
