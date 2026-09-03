import "@testing-library/jest-dom/vitest";
import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { ChatHistoryScreen } from "../ChatHistoryScreen";

describe("Chat History screen", () => {
  it("shows 10-point average, counts, New Issues, and dimension trends", () => {
    render(<ChatHistoryScreen />);

    const stats = within(screen.getByRole("group", { name: "Chat history summary" }));
    expect(stats.getByText("Average rating").parentElement).toHaveTextContent("8.2 / 10");
    expect(stats.getByText("Rated conversations").parentElement).toHaveTextContent("24");
    expect(stats.getByText("Low-scoring").parentElement).toHaveTextContent("3");
    expect(stats.getByText("New Issues created").parentElement).toHaveTextContent("5");

    const trends = within(screen.getByLabelText("Dimension trends"));
    for (const dimension of ["relevance", "accuracy", "completeness", "traceability", "actionability"]) {
      expect(trends.getByText(dimension)).toBeInTheDocument();
    }
    // Trends use a meter (value + text), not colour alone.
    expect(trends.getAllByRole("meter")).toHaveLength(5);
  });
});
