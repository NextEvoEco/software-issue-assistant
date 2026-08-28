import { useEffect, useMemo, useRef, useState, type DragEvent, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';

import { ApiError } from '@shared/api/client';
import { useLanguage } from '@shared/i18n/languageContext';
import type { LocaleCode } from '@shared/i18n/locales';
import { useSession } from '@shared/session/sessionContext';
import { THEME_PREFERENCES, type ThemePreference } from '@shared/theme/theme';
import { useTheme } from '@shared/theme/themeContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Dialog } from '@shared/ui/Dialog';
import { TextField } from '@shared/ui/TextField';

import { readSettings, saveSettings, uploadAvatar, type PersonalSettingsView } from './settingsApi';

const MAX_AVATAR_BYTES = 5 * 1024 * 1024;
const ALLOWED_AVATAR_TYPES = new Set(['image/jpeg', 'image/png', 'image/webp', 'image/jpg']);

type SaveStatus = 'idle' | 'saving' | 'success' | 'failure';

interface Draft {
  display_name: string;
  locale: LocaleCode;
  theme: ThemePreference;
}

function initials(name: string): string {
  const parts = name.trim().split(/\s+/).filter(Boolean);
  if (parts.length === 0) {
    return '?';
  }
  if (parts.length === 1) {
    return parts[0]!.slice(0, 2).toUpperCase();
  }
  return `${parts[0]!.slice(0, 1)}${parts[1]!.slice(0, 1)}`.toUpperCase();
}

export function PersonalSettingsPage() {
  const navigate = useNavigate();
  const { client, user, updateUser } = useSession();
  const { locale, setLocale, available } = useLanguage();
  const { preference, setPreference } = useTheme();
  const fileInput = useRef<HTMLInputElement>(null);
  const [saved, setSaved] = useState<PersonalSettingsView | null>(null);
  const [draft, setDraft] = useState<Draft | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [avatarError, setAvatarError] = useState<string | null>(null);
  const [saveStatus, setSaveStatus] = useState<SaveStatus>('idle');
  const [progress, setProgress] = useState<number | null>(null);
  const [leaveTo, setLeaveTo] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    void readSettings(client)
      .then((settings) => {
        if (cancelled) {
          return;
        }
        setSaved(settings);
        setDraft({
          display_name: settings.display_name,
          locale: settings.locale,
          theme: settings.theme,
        });
        setLocale(settings.locale);
        setPreference(settings.theme);
      })
      .catch((caught: unknown) => {
        if (!cancelled) {
          setError(caught instanceof ApiError ? caught.message : 'Unable to load settings.');
        }
      });
    return () => {
      cancelled = true;
    };
  }, [client, setLocale, setPreference]);

  const dirty = useMemo(() => {
    if (!saved || !draft) {
      return false;
    }
    return (
      draft.display_name !== saved.display_name ||
      draft.locale !== saved.locale ||
      draft.theme !== saved.theme
    );
  }, [draft, saved]);

  useEffect(() => {
    if (!dirty) {
      return;
    }
    const onBeforeUnload = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = '';
    };
    window.addEventListener('beforeunload', onBeforeUnload);
    return () => window.removeEventListener('beforeunload', onBeforeUnload);
  }, [dirty]);

  useEffect(() => {
    if (!dirty) {
      return;
    }
    const onClick = (event: MouseEvent) => {
      if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey) {
        return;
      }
      const anchor = (event.target as HTMLElement | null)?.closest('a');
      if (!anchor) {
        return;
      }
      const href = anchor.getAttribute('href');
      if (!href || href.startsWith('http') || href === '/settings') {
        return;
      }
      event.preventDefault();
      event.stopPropagation();
      setLeaveTo(href);
    };
    document.addEventListener('click', onClick, true);
    return () => document.removeEventListener('click', onClick, true);
  }, [dirty]);

  function patchDraft(next: Partial<Draft>) {
    setDraft((current) => (current ? { ...current, ...next } : current));
    setSaveStatus('idle');
    if (next.locale) {
      setLocale(next.locale);
    }
    if (next.theme) {
      setPreference(next.theme);
    }
  }

  function revertDraft() {
    if (!saved) {
      return;
    }
    setDraft({
      display_name: saved.display_name,
      locale: saved.locale,
      theme: saved.theme,
    });
    setLocale(saved.locale);
    setPreference(saved.theme);
    setSaveStatus('idle');
    setError(null);
  }

  async function persist(): Promise<boolean> {
    if (!draft) {
      return false;
    }
    setSaveStatus('saving');
    setError(null);
    try {
      const next = await saveSettings(draft, client);
      setSaved(next);
      setDraft({
        display_name: next.display_name,
        locale: next.locale,
        theme: next.theme,
      });
      setLocale(next.locale);
      setPreference(next.theme);
      updateUser({ display_name: next.display_name });
      setSaveStatus('success');
      return true;
    } catch (caught) {
      setSaveStatus('failure');
      setError(caught instanceof ApiError ? caught.message : 'Settings could not be saved.');
      return false;
    }
  }

  async function onSave(event: FormEvent) {
    event.preventDefault();
    await persist();
  }

  async function acceptFile(file: File) {
    setAvatarError(null);
    const type = file.type === 'image/jpg' ? 'image/jpeg' : file.type;
    if (!ALLOWED_AVATAR_TYPES.has(type) && !ALLOWED_AVATAR_TYPES.has(file.type)) {
      setAvatarError('Use a JPEG, PNG, or WebP image.');
      return;
    }
    if (file.size > MAX_AVATAR_BYTES) {
      setAvatarError('Maximum file size is 5 MB.');
      return;
    }
    setProgress(32);
    try {
      const objectUrl = URL.createObjectURL(file);
      setPreview((current) => {
        if (current) {
          URL.revokeObjectURL(current);
        }
        return objectUrl;
      });
      setProgress(72);
      const next = await uploadAvatar(file, client);
      setSaved(next);
      setProgress(100);
    } catch (caught) {
      setAvatarError(
        caught instanceof ApiError ? caught.message : 'The avatar could not be uploaded.',
      );
      setProgress(null);
    }
  }

  function onDrop(event: DragEvent<HTMLButtonElement>) {
    event.preventDefault();
    const file = event.dataTransfer.files[0];
    if (file) {
      void acceptFile(file);
    }
  }

  async function confirmLeave(action: 'save' | 'discard' | 'stay') {
    const target = leaveTo;
    if (action === 'stay' || !target) {
      setLeaveTo(null);
      return;
    }
    if (action === 'discard') {
      revertDraft();
      setLeaveTo(null);
      navigate(target);
      return;
    }
    const ok = await persist();
    if (ok) {
      setLeaveTo(null);
      navigate(target);
    }
  }

  if (!draft || !saved) {
    return (
      <section className="workspace">
        <p role="status">Loading settings…</p>
      </section>
    );
  }

  return (
    <section className="workspace">
      <div className="workspace__topline">
        <div>
          Workspace <span className="muted">/</span> <strong>Personal Settings</strong>
        </div>
        <div className="workspace__top-actions">
          {dirty ? (
            <span className="status-pill" role="status">
              Unsaved changes
            </span>
          ) : null}
          <span>{user?.email ?? saved.email}</span>
        </div>
      </div>
      <form onSubmit={(event) => void onSave(event)}>
        <header className="workspace__hero">
          <div>
            <h1>Personal Settings</h1>
            <p className="subtitle">Profile, avatar, language, theme, and saved preference states.</p>
          </div>
          <div className="form-actions" style={{ marginTop: 0 }}>
            <Button type="button" onClick={revertDraft} disabled={!dirty || saveStatus === 'saving'}>
              Cancel
            </Button>
            <Button type="submit" variant="primary" disabled={!dirty || saveStatus === 'saving'}>
              {saveStatus === 'saving' ? 'Saving…' : 'Save changes'}
            </Button>
          </div>
        </header>
        <div className="workspace__content">
          {error && saveStatus !== 'failure' ? <Callout tone="error">{error}</Callout> : null}
          <section className="grid-2">
            <div className="card">
              <h2>Profile</h2>
              <div className="stack">
                <TextField
                  label="Display name"
                  value={draft.display_name}
                  onChange={(event) => patchDraft({ display_name: event.target.value })}
                />
                <TextField label="Email" value={saved.email} readOnly />
                <div className="avatar-row">
                  <div className="avatar" aria-hidden="true">
                    {preview ? <img src={preview} alt="" /> : initials(draft.display_name)}
                  </div>
                  <button
                    type="button"
                    className="dropzone"
                    onClick={() => fileInput.current?.click()}
                    onDragOver={(event) => event.preventDefault()}
                    onDrop={onDrop}
                  >
                    <strong>Upload avatar</strong>
                    <p className="muted">Drop an image or click to upload. Maximum file size is 5 MB.</p>
                    {progress !== null ? (
                      <div
                        className="progress"
                        role="progressbar"
                        aria-label="Avatar upload progress"
                        aria-valuemin={0}
                        aria-valuemax={100}
                        aria-valuenow={progress}
                      >
                        <span style={{ width: `${progress}%` }} />
                      </div>
                    ) : null}
                    {avatarError ? (
                      <p className="field__hint field__hint--error" role="alert">
                        {avatarError}
                      </p>
                    ) : null}
                  </button>
                  <input
                    ref={fileInput}
                    className="visually-hidden"
                    type="file"
                    accept="image/jpeg,image/png,image/webp"
                    aria-label="Avatar file"
                    onChange={(event) => {
                      const file = event.target.files?.[0];
                      if (file) {
                        void acceptFile(file);
                      }
                      event.target.value = '';
                    }}
                  />
                </div>
              </div>
            </div>
            <div className="card">
              <h2>Theme</h2>
              <div className="segmented" role="group" aria-label="Theme selection">
                {THEME_PREFERENCES.map((theme) => (
                  <button
                    key={theme}
                    type="button"
                    className={`segment${draft.theme === theme ? ' segment--active' : ''}`}
                    aria-pressed={draft.theme === theme}
                    onClick={() => patchDraft({ theme })}
                  >
                    {theme === 'light' ? 'Light' : theme === 'dark' ? 'Dark' : 'System'}
                  </button>
                ))}
              </div>
              <p className="muted">
                System follows the operating system preference and updates the preview immediately
                when the OS theme changes.
              </p>
              <h2 style={{ marginTop: 20 }}>Save status</h2>
              <div className="stack">
                {saveStatus === 'saving' ? <Callout>Saving your settings…</Callout> : null}
                {saveStatus === 'success' ? (
                  <Callout tone="success">Settings saved successfully.</Callout>
                ) : null}
                {saveStatus === 'failure' ? (
                  <Callout tone="error">{error ?? 'Settings could not be saved.'}</Callout>
                ) : null}
                {saveStatus === 'idle' && !dirty ? (
                  <Callout tone="info">No unsaved changes.</Callout>
                ) : null}
              </div>
            </div>
          </section>
          <section className="card">
            <h2>Language</h2>
            <div className="language-grid" role="radiogroup" aria-label="Product language">
              {available.map((item) => (
                <button
                  key={item.code}
                  type="button"
                  className={`language-option${draft.locale === item.code ? ' language-option--active' : ''}`}
                  role="radio"
                  aria-checked={draft.locale === item.code}
                  onClick={() => patchDraft({ locale: item.code })}
                >
                  <b>{item.englishName}</b>
                  <span>{item.code}</span>
                </button>
              ))}
            </div>
          </section>
        </div>
      </form>
      {leaveTo ? (
        <Dialog
          title="Unsaved changes"
          description="Save, discard, or stay on Personal Settings."
          onDismiss={() => void confirmLeave('stay')}
          actions={
            <>
              <Button onClick={() => void confirmLeave('stay')}>Stay on page</Button>
              <Button onClick={() => void confirmLeave('discard')}>Discard changes</Button>
              <Button variant="primary" onClick={() => void confirmLeave('save')}>
                Save changes
              </Button>
            </>
          }
        />
      ) : null}
      <span className="visually-hidden" aria-live="polite">
        {locale} {preference}
      </span>
    </section>
  );
}
