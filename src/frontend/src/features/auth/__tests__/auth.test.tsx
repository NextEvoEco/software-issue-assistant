import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { App } from "../../../app/App";

describe("auth feature", () => {
  it("logs in active users and logs out only after confirmation", async () => {
    render(<App />);
    const form = within(screen.getByRole("form", { name: "Sign in form" }));

    await userEvent.type(form.getByLabelText("Password"), "password");
    await userEvent.click(form.getByRole("button", { name: "Sign in" }));

    expect(screen.getByRole("heading", { name: "Problem Trace Search" })).toBeInTheDocument();

    await userEvent.click(screen.getByRole("button", { name: "Sign out" }));
    expect(screen.getByRole("dialog", { name: "Log out of this workspace?" })).toBeInTheDocument();

    await userEvent.click(screen.getByRole("button", { name: "Cancel" }));
    expect(screen.getByRole("heading", { name: "Problem Trace Search" })).toBeInTheDocument();

    await userEvent.click(screen.getByRole("button", { name: "Sign out" }));
    await userEvent.click(screen.getByRole("button", { name: "Log out" }));

    expect(screen.getByRole("heading", { name: "Welcome back" })).toBeInTheDocument();
  });

  it("shows invalid and inactive login states", async () => {
    render(<App />);
    const form = within(screen.getByRole("form", { name: "Sign in form" }));

    await userEvent.type(form.getByLabelText("Password"), "wrong");
    await userEvent.click(form.getByRole("button", { name: "Sign in" }));
    expect(form.getByRole("alert")).toHaveTextContent("Invalid credentials.");

    await userEvent.clear(form.getByLabelText("Email"));
    await userEvent.type(form.getByLabelText("Email"), "inactive@example.com");
    await userEvent.clear(form.getByLabelText("Password"));
    await userEvent.type(form.getByLabelText("Password"), "password");
    await userEvent.click(form.getByRole("button", { name: "Sign in" }));
    expect(form.getByRole("alert")).toHaveTextContent("This account is inactive.");
  });

  it("shows field errors under empty login fields", async () => {
    render(<App />);
    const form = within(screen.getByRole("form", { name: "Sign in form" }));

    await userEvent.click(form.getByRole("button", { name: "Sign in" }));
    expect(form.getByText("Password is required.")).toBeInTheDocument();
    expect(form.getByLabelText("Password")).toHaveClass("field-error");
    expect(form.getByLabelText("Password")).toHaveAttribute("aria-invalid", "true");
    expect(form.queryByRole("alert")).not.toBeInTheDocument();

    await userEvent.clear(form.getByLabelText("Email"));
    await userEvent.click(form.getByRole("button", { name: "Sign in" }));
    expect(form.getByText("Email is required.")).toBeInTheDocument();
    expect(form.getByLabelText("Email")).toHaveClass("field-error");
  });

  it("routes locked users to the locked account screen", async () => {
    render(<App />);
    const form = within(screen.getByRole("form", { name: "Sign in form" }));

    await userEvent.clear(form.getByLabelText("Email"));
    await userEvent.type(form.getByLabelText("Email"), "locked@example.com");
    await userEvent.type(form.getByLabelText("Password"), "password");
    await userEvent.click(form.getByRole("button", { name: "Sign in" }));

    expect(screen.getByRole("heading", { name: "Account temporarily locked" })).toBeInTheDocument();
    expect(screen.getByText("locked@example.com")).toBeInTheDocument();

    await userEvent.click(screen.getByRole("button", { name: "Back to sign in" }));
    expect(screen.getByRole("heading", { name: "Welcome back" })).toBeInTheDocument();
  });
});
