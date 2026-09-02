import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { UserManagementScreen } from "../UserManagementScreen";

const admin = { id: "admin-1", email: "wei.chen@example.com", role: "admin" as const };

describe("User management screen", () => {
  it("renders stat cards, account list, and filters accounts", async () => {
    render(<UserManagementScreen user={admin} />);

    expect(screen.getByRole("heading", { name: "User Management" })).toBeInTheDocument();
    const stats = within(screen.getByRole("group", { name: "Account statistics" }));
    expect(stats.getByText("Total users").parentElement).toHaveTextContent("3");
    expect(stats.getByText("Active").parentElement).toHaveTextContent("2");
    expect(stats.getByText("Inactive").parentElement).toHaveTextContent("1");

    await userEvent.type(screen.getByLabelText("Search"), "alice");
    const rows = within(screen.getByRole("table")).getAllByRole("row").slice(1);
    expect(rows).toHaveLength(1);
    expect(rows[0]).toHaveTextContent("alice@example.com");
  });

  it("creates an account with a single role and reports a welcome email", async () => {
    render(<UserManagementScreen user={admin} />);

    await userEvent.type(screen.getByLabelText("Email"), "carol@example.com");
    await userEvent.click(screen.getByRole("button", { name: "Create account" }));

    expect(screen.getByText(/carol@example.com created/)).toHaveTextContent("welcome email");
    expect(screen.getByText("Total users").parentElement).toHaveTextContent("4");
  });
});
