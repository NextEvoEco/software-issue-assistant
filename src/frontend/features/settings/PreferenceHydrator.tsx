import { useEffect, useRef } from 'react';

import { readSettings } from '@features/settings/settingsApi';
import { useLanguage } from '@shared/i18n/languageContext';
import { isLocaleCode } from '@shared/i18n/locales';
import { useSession } from '@shared/session/sessionContext';
import { isThemePreference } from '@shared/theme/theme';
import { useTheme } from '@shared/theme/themeContext';

/**
 * After sign-in, server preferences win over a stale localStorage cache so language
 * and theme survive a new browser without visiting Settings first.
 */
export function PreferenceHydrator() {
  const { status, client, user, updateUser } = useSession();
  const { setLocale } = useLanguage();
  const { setPreference } = useTheme();
  const appliedFor = useRef<string | null>(null);

  useEffect(() => {
    if (status !== 'signed_in' || !user) {
      appliedFor.current = null;
      return;
    }
    if (appliedFor.current === user.id) {
      return;
    }
    let cancelled = false;
    void readSettings(client)
      .then((settings) => {
        if (cancelled) {
          return;
        }
        appliedFor.current = user.id;
        if (isLocaleCode(settings.locale)) {
          setLocale(settings.locale);
        }
        if (isThemePreference(settings.theme)) {
          setPreference(settings.theme);
        }
        if (settings.display_name !== user.display_name) {
          updateUser({ display_name: settings.display_name });
        }
      })
      .catch(() => {
        if (!cancelled) {
          appliedFor.current = user.id;
        }
      });
    return () => {
      cancelled = true;
    };
  }, [client, setLocale, setPreference, status, updateUser, user]);

  return null;
}
