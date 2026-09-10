import "@testing-library/jest-dom/vitest";
import { fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it } from "vitest";

import { AppProviders } from "../../../app/providers";
import { ThemeProvider } from "../../../shared/theme/useTheme";
import { THEME_STORAGE_KEY } from "../../../shared/theme/initTheme";
import { PersonalSettingsScreen } from "../PersonalSettingsScreen";

const user = { id: "user-1", email: "wei.chen@example.com", role: "admin" as const };

function renderSettings() {
  return render(
    <ThemeProvider>
      <AppProviders>
        <PersonalSettingsScreen user={user} />
      </AppProviders>
    </ThemeProvider>,
  );
}

describe("personal settings", () => {
  beforeEach(() => {
    window.localStorage.clear();
    document.documentElement.removeAttribute("data-theme");
  });

  it("shows only the current user profile and supports save and cancel states", async () => {
    renderSettings();

    expect(screen.getByDisplayValue("wei chen")).toBeInTheDocument();
    expect(screen.getByDisplayValue("wei.chen@example.com")).toBeInTheDocument();

    await userEvent.clear(screen.getByLabelText("Display name"));
    await userEvent.type(screen.getByLabelText("Display name"), "Wei Chen");
    expect(screen.getByText("Unsaved changes")).toBeInTheDocument();

    await userEvent.click(screen.getByRole("button", { name: "Cancel" }));
    expect(screen.getByText("Changes were cancelled.")).toBeInTheDocument();

    await userEvent.clear(screen.getByLabelText("Display name"));
    await userEvent.type(screen.getByLabelText("Display name"), "Wei Chen");
    await userEvent.click(screen.getByRole("button", { name: "Save changes" }));
    expect(screen.getByRole("button", { name: "Saving..." })).toBeInTheDocument();
    expect(await screen.findByText("Settings saved successfully.")).toBeInTheDocument();
    expect(screen.getByDisplayValue("Wei Chen")).toBeInTheDocument();
  });

  it("persists language and theme preferences across sessions", async () => {
    const { unmount } = renderSettings();
    const languageGroup = screen.getByRole("radiogroup", { name: "Product language" });

    expect(within(languageGroup).getAllByRole("radio")).toHaveLength(9);
    await userEvent.click(within(languageGroup).getByRole("radio", { name: /Traditional Chinese/ }));
    await userEvent.click(screen.getByRole("button", { name: "Dark" }));
    expect(document.documentElement).toHaveAttribute("data-theme", "dark");
    expect(window.localStorage.getItem(THEME_STORAGE_KEY)).toBe("dark");
    await userEvent.click(screen.getByRole("button", { name: "Save changes" }));
    await screen.findByText("Settings saved successfully.");
    expect(document.documentElement).toHaveAttribute("lang", "zh-TW");
    expect(document.documentElement).toHaveAttribute("data-theme", "dark");

    unmount();
    renderSettings();
    expect(document.documentElement).toHaveAttribute("lang", "zh-TW");
    expect(document.documentElement).toHaveAttribute("data-theme", "dark");
    expect(screen.getByRole("radio", { name: /Traditional Chinese/ })).toHaveAttribute(
      "aria-checked",
      "true",
    );
    expect(screen.getByRole("button", { name: "Dark" })).toHaveClass("active");
  });

  it("applies system theme immediately without data-theme", async () => {
    renderSettings();
    await userEvent.click(screen.getByRole("button", { name: "Dark" }));
    expect(document.documentElement).toHaveAttribute("data-theme", "dark");
    await userEvent.click(screen.getByRole("button", { name: "System" }));
    expect(document.documentElement).not.toHaveAttribute("data-theme");
    expect(window.localStorage.getItem(THEME_STORAGE_KEY)).toBe("system");
  });

  it("validates avatar format and size", async () => {
    renderSettings();

    const upload = screen.getByLabelText("Upload avatar");
    fireEvent.change(upload, {
      target: { files: [new File(["avatar"], "avatar.gif", { type: "image/gif" })] },
    });
    expect(screen.getByRole("alert")).toHaveTextContent("Unsupported avatar format.");

    fireEvent.change(upload, {
      target: {
        files: [
          new File([new Uint8Array(5 * 1024 * 1024 + 1)], "avatar.png", { type: "image/png" }),
        ],
      },
    });
    expect(screen.getByRole("alert")).toHaveTextContent("Avatar file is too large.");
  });

  it("marks an empty display name as a field error", async () => {
    renderSettings();

    await userEvent.clear(screen.getByLabelText("Display name"));
    await userEvent.click(screen.getByRole("button", { name: "Save changes" }));
    expect(screen.getByLabelText("Display name")).toHaveClass("field-error");
    expect(screen.getByText("Display name is required.")).toBeInTheDocument();
    expect(screen.getByText("Save failed. Try again.")).toBeInTheDocument();
  });
});
