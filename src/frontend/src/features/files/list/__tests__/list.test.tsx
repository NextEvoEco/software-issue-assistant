import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { FileListScreen } from "../FileListScreen";

describe("File list screen", () => {
  it("lists files and shows the selected file's detail in the right panel", async () => {
    render(<FileListScreen />);

    const list = within(screen.getByRole("region", { name: "File list" }));
    expect(list.getByText("incident-2043.md")).toBeInTheDocument();
    expect(list.getByText("release-notes.md")).toBeInTheDocument();

    await userEvent.click(list.getByText("release-notes.md"));
    const detail = within(screen.getByRole("complementary", { name: "File detail" }));
    expect(detail.getByRole("heading", { name: "release-notes.md" })).toBeInTheDocument();
    // 15-field, 3-category coverage with text status.
    expect(within(detail.getByLabelText("RAG field coverage")).getAllByRole("listitem")).toHaveLength(15);
  });

  it("soft-deletes a file after confirmation", async () => {
    render(<FileListScreen />);

    const detail = within(screen.getByRole("complementary", { name: "File detail" }));
    await userEvent.click(detail.getByRole("button", { name: "Delete file" }));
    expect(screen.getByRole("alertdialog", { name: "Confirm delete" })).toHaveTextContent("recovered within 30 days");

    await userEvent.click(screen.getByRole("button", { name: "Confirm delete" }));
    const list = within(screen.getByRole("region", { name: "File list" }));
    expect(list.queryByText("incident-2043.md")).not.toBeInTheDocument();
  });
});
