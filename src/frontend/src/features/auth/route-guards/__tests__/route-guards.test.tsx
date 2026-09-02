import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { App } from "../../../../app/App";
import { ForbiddenScreen, resolveRouteAccess } from "../../RouteGuards";

describe("route guards", () => {
  it("resolves login-required, forbidden, and allowed route access", () => {
    expect(resolveRouteAccess({ route: "settings" }, null)).toEqual({
      state: "login_required",
    });
    expect(
      resolveRouteAccess({ route: "audit", requiredRole: "admin" }, {
        id: "user-1",
        email: "user@example.com",
        role: "user",
      }),
    ).toEqual({ state: "forbidden", requiredRole: "admin", currentRole: "user" });
    expect(
      resolveRouteAccess({ route: "audit", requiredRole: "admin" }, {
        id: "admin-1",
        email: "admin@example.com",
        role: "admin",
      }),
    ).toEqual({ state: "allowed" });
  });

  it("renders forbidden details from the design contract", async () => {
    render(
      <ForbiddenScreen
        currentEmail="viewer.lee@example.com"
        currentRole="user"
        requiredRole="admin"
        onBack={() => undefined}
      />,
    );

    expect(screen.getByRole("heading", { name: "Forbidden" })).toBeInTheDocument();
    expect(screen.getByText("403")).toBeInTheDocument();
    expect(screen.getByText("Required: Admin")).toBeInTheDocument();
    expect(screen.getByText("Current: User")).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "Contact admin" })).toHaveAttribute(
      "href",
      "mailto:admin@example.com",
    );
  });

  it("hides admin-only navigation for normal users and shows it for admins", async () => {
    const { unmount } = render(<App />);
    const userForm = within(screen.getByRole("form", { name: "Sign in form" }));

    await userEvent.clear(userForm.getByLabelText("Email"));
    await userEvent.type(userForm.getByLabelText("Email"), "viewer.lee@example.com");
    await userEvent.type(userForm.getByLabelText("Password"), "password");
    await userEvent.click(userForm.getByRole("button", { name: "Sign in" }));
    expect(screen.queryByRole("button", { name: "Audit" })).not.toBeInTheDocument();

    unmount();
    render(<App />);
    const adminForm = within(screen.getByRole("form", { name: "Sign in form" }));
    await userEvent.type(adminForm.getByLabelText("Password"), "password");
    await userEvent.click(adminForm.getByRole("button", { name: "Sign in" }));
    expect(screen.getByRole("button", { name: "Audit" })).toBeInTheDocument();
  });
});
