import type { ApiClient } from '@shared/api/client';
import { apiClient } from '@shared/api/client';
import type { LocaleCode } from '@shared/i18n/locales';
import type { ThemePreference } from '@shared/theme/theme';

export interface PersonalSettingsView {
  user_id: string;
  email: string;
  display_name: string;
  locale: LocaleCode;
  theme: ThemePreference;
  has_avatar: boolean;
  avatar_content_type: string | null;
}

export function readSettings(client: ApiClient = apiClient): Promise<PersonalSettingsView> {
  return client.request<PersonalSettingsView>('/settings');
}

export function saveSettings(
  payload: { display_name: string; locale: LocaleCode; theme: ThemePreference },
  client: ApiClient = apiClient,
): Promise<PersonalSettingsView> {
  return client.request<PersonalSettingsView>('/settings', { method: 'PUT', body: payload });
}

export function uploadAvatar(file: File, client: ApiClient = apiClient): Promise<PersonalSettingsView> {
  const body = new FormData();
  body.append('file', file);
  return client.upload<PersonalSettingsView>('/settings/avatar', body);
}
