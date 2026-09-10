import { initTheme } from "./shared/theme/initTheme";
import React from "react";
import { createRoot } from "react-dom/client";

import { App } from "./app/App";
import "./shared/styles/tokens.css";
import "./app/styles.css";

initTheme();

createRoot(document.getElementById("root") as HTMLElement).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);

