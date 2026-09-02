import "@testing-library/jest-dom/vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { SmtpSettingsScreen } from "../SmtpSettingsScreen";

const admin = { id: "admin-1", email: "wei.chen@example.com", role: "admin" as const };

describe("SMTP settings screen", () => {
  it("renders admin SMTP configuration and saves masked credential state", async () => {
    render(<SmtpSettingsScreen user={admin} />);

    expect(screen.getByRole("heading", { name: "SMTP Settings" })).toBeInTheDocument();
    expect(screen.getByText("Admin only")).toBeInTheDocument();
    expect(screen.getByLabelText("Host")).toHaveValue("smtp.example.com");
    expect(screen.getByLabelText("Encryption")).toHaveValue("starttls");

    await userEvent.type(screen.getByLabelText("Password"), "smtp-secret-value");
    await userEvent.click(screen.getByRole("button", { name: "Save settings" }));

    expect(screen.getByText("SMTP settings saved with masked credentials.")).toBeInTheDocument();
    expect(screen.queryByText("smtp-secret-value")).not.toBeInTheDocument();
  });

  it("tests success and failure states without blocking unrelated operations", async () => {
    render(<SmtpSettingsScreen user={admin} />);

    await userEvent.click(screen.getByRole("button", { name: "Test connection" }));
    expect(screen.getByText(/Connection succeeded/)).toBeInTheDocument();

    await userEvent.clear(screen.getByLabelText("Host"));
    await userEvent.type(screen.getByLabelText("Host"), "fail.smtp.example.com");
    await userEvent.click(screen.getByRole("button", { name: "Test connection" }));

    expect(screen.getByRole("alert")).toHaveTextContent("failure was logged");
  });
});
