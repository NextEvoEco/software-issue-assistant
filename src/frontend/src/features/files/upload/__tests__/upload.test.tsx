import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { FileUploadScreen } from "../FileUploadScreen";

describe("File upload screen", () => {
  it("uploads a supported file with a document type and shows it in the queue", async () => {
    render(<FileUploadScreen />);

    expect(screen.getByLabelText("Document type")).toBeInTheDocument();
    await userEvent.clear(screen.getByLabelText("File name"));
    await userEvent.type(screen.getByLabelText("File name"), "incident.md");
    await userEvent.click(screen.getByRole("button", { name: "Upload" }));

    const table = screen.getByRole("table");
    expect(within(table).getByText("incident.md")).toBeInTheDocument();
    expect(within(table).getByText("uploading")).toBeInTheDocument();
    await userEvent.click(within(table).getByRole("button", { name: "Cancel" }));
    expect(within(table).getByText("cancelled")).toBeInTheDocument();
  });

  it("rejects unsupported formats and oversize files with clear messages", async () => {
    render(<FileUploadScreen />);

    await userEvent.clear(screen.getByLabelText("File name"));
    await userEvent.type(screen.getByLabelText("File name"), "photo.png");
    await userEvent.click(screen.getByRole("button", { name: "Upload" }));
    expect(screen.getByRole("alert")).toHaveTextContent("Unsupported file type");

    await userEvent.clear(screen.getByLabelText("File name"));
    await userEvent.type(screen.getByLabelText("File name"), "huge.pdf");
    await userEvent.clear(screen.getByLabelText("Size (bytes)"));
    await userEvent.type(screen.getByLabelText("Size (bytes)"), `${21 * 1024 * 1024}`);
    await userEvent.click(screen.getByRole("button", { name: "Upload" }));
    expect(screen.getByRole("alert")).toHaveTextContent("20 MB size limit");
  });

  it("blocks upload when there is no valid LLM configuration", async () => {
    render(<FileUploadScreen blocked />);
    expect(screen.getByRole("alert")).toHaveTextContent("blocked until an administrator");
  });
});
