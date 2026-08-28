import { BrowserRouter, MemoryRouter } from 'react-router-dom';

import { AppProviders, type AppProvidersProps } from './providers/AppProviders';
import { AppRoutes } from './routes';

export interface AppProps extends Omit<AppProvidersProps, 'children'> {
  /** Tests drive routing through a MemoryRouter; production uses the browser history. */
  initialEntries?: string[];
}

export function App({ initialEntries, ...providerProps }: AppProps) {
  const routes = <AppRoutes />;

  return (
    <AppProviders {...providerProps}>
      {initialEntries ? (
        <MemoryRouter initialEntries={initialEntries}>{routes}</MemoryRouter>
      ) : (
        <BrowserRouter>{routes}</BrowserRouter>
      )}
    </AppProviders>
  );
}
