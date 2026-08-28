import type { ReactNode } from 'react';

import type { ApiClient } from '@shared/api/client';
import type { LocaleCode } from '@shared/i18n/locales';
import type { SignedInUser } from '@shared/session/sessionContext';
import type { ThemePreference } from '@shared/theme/theme';

import { LanguageProvider } from './LanguageProvider';
import { SessionProvider } from './SessionProvider';
import { ThemeProvider } from './ThemeProvider';

export interface AppProvidersProps {
  children: ReactNode;
  initialLocale?: LocaleCode;
  initialTheme?: ThemePreference;
  initialUser?: SignedInUser | null;
  apiClient?: ApiClient;
}

export function AppProviders({
  children,
  initialLocale,
  initialTheme,
  initialUser,
  apiClient,
}: AppProvidersProps) {
  return (
    <ThemeProvider {...(initialTheme ? { initialPreference: initialTheme } : {})}>
      <LanguageProvider {...(initialLocale ? { initialLocale } : {})}>
        <SessionProvider
          {...(initialUser !== undefined ? { initialUser } : {})}
          {...(apiClient ? { client: apiClient } : {})}
        >
          {children}
        </SessionProvider>
      </LanguageProvider>
    </ThemeProvider>
  );
}
