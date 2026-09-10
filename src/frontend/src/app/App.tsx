import { AppShell } from "./AppShell";
import { AppProviders } from "./providers";
import { ThemeProvider } from "../shared/theme/useTheme";

export function App() {
  return (
    <ThemeProvider>
      <AppProviders>
        <AppShell />
      </AppProviders>
    </ThemeProvider>
  );
}

