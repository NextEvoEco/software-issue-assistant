import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { App } from "../App";

describe("application shell", () => {
  it("renders the SPA shell and blocks protected routes until signed in", async () => {
    render(<App />);

    expect(screen.getByRole("heading", { name: "Software Issue Assistant" })).toBeInTheDocument();
    expect(screen.getByRole("alert")).toHaveTextContent("Authentication required");

    const form = within(screen.getByRole("form", { name: "Sign in form" }));
    await userEvent.type(form.getByLabelText("Password"), "password");
    await userEvent.click(form.getByRole("button", { name: "Sign in" }));

    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
    expect(screen.getByRole("heading", { name: "Problem Trace Search" })).toBeInTheDocument();
  });

  it("applies all supported locales and Arabic RTL", async () => {
    render(<App />);

    const language = screen.getByLabelText("Language");
    for (const locale of ["en-US", "zh-TW", "zh-CN", "ja-JP", "ko-KR", "fr-FR", "es-ES", "ru"]) {
      await userEvent.selectOptions(language, locale);
      expect(document.documentElement).toHaveAttribute("lang", locale);
      expect(document.documentElement).toHaveAttribute("dir", "ltr");
    }

    await userEvent.selectOptions(language, "ar");
    expect(document.documentElement).toHaveAttribute("lang", "ar");
    expect(document.documentElement).toHaveAttribute("dir", "rtl");
  });

  it("applies light, dark, and system theme modes", async () => {
    render(<App />);

    const theme = screen.getByLabelText("Theme");
    for (const mode of ["light", "dark", "system"]) {
      await userEvent.selectOptions(theme, mode);
      expect(document.documentElement).toHaveAttribute("data-theme", mode);
    }
  });

  it("owns conversation context in the frontend shell", async () => {
    render(<App />);
    const form = within(screen.getByRole("form", { name: "Sign in form" }));
    await userEvent.type(form.getByLabelText("Password"), "password");
    await userEvent.click(form.getByRole("button", { name: "Sign in" }));

    const context = screen.getByLabelText("Conversation context");
    await userEvent.type(context, "trace context");

    expect(context).toHaveValue("trace context");
  });
});
