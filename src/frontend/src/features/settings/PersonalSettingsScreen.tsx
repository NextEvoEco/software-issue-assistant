import { useMemo, useState } from "react";

import type { AuthUser } from "../auth/AuthScreens";
import { useAppSettings, type Locale } from "../../app/providers";
import { useTheme, type ThemeMode } from "../../shared/theme/useTheme";

const languages: Array<{ value: Locale; label: string; dir?: "rtl" }> = [
  { value: "en-US", label: "English" },
  { value: "zh-TW", label: "Traditional Chinese" },
  { value: "zh-CN", label: "Simplified Chinese" },
  { value: "ja-JP", label: "Japanese" },
  { value: "ko-KR", label: "Korean" },
  { value: "fr-FR", label: "French" },
  { value: "es-ES", label: "Spanish" },
  { value: "ru", label: "Russian" },
  { value: "ar", label: "Arabic", dir: "rtl" },
];

type SaveState = "clean" | "unsaved" | "saving" | "success" | "failure" | "cancelled";

export function PersonalSettingsScreen({ user }: { user: AuthUser }) {
  const { locale, setLocale } = useAppSettings();
  const { theme, setTheme } = useTheme();
  const [savedName, setSavedName] = useState(displayNameFromEmail(user.email));
  const [displayName, setDisplayName] = useState(savedName);
  const [draftLocale, setDraftLocale] = useState(locale);
  const [avatarName, setAvatarName] = useState("");
  const [avatarError, setAvatarError] = useState("");
  const [saveState, setSaveState] = useState<SaveState>("clean");

  const initials = useMemo(
    () =>
      displayName
        .split(/\s+/)
        .filter(Boolean)
        .slice(0, 2)
        .map((part) => part[0]?.toUpperCase())
        .join("") || "U",
    [displayName],
  );
  const hasUnsavedChanges =
    displayName !== savedName || draftLocale !== locale || Boolean(avatarName);

  function markUnsaved() {
    if (saveState !== "saving") {
      setSaveState("unsaved");
    }
  }

  function onAvatarChange(file: File | undefined) {
    if (!file) {
      return;
    }
    if (!["image/png", "image/jpeg", "image/webp"].includes(file.type)) {
      setAvatarError("Unsupported avatar format.");
      setSaveState("failure");
      return;
    }
    if (file.size > 5 * 1024 * 1024) {
      setAvatarError("Avatar file is too large.");
      setSaveState("failure");
      return;
    }
    setAvatarError("");
    setAvatarName(file.name);
    markUnsaved();
  }

  function save() {
    if (displayName.trim().length === 0 || avatarError) {
      setSaveState("failure");
      return;
    }
    setSaveState("saving");
    window.setTimeout(() => {
      setSavedName(displayName.trim());
      setDisplayName(displayName.trim());
      setLocale(draftLocale);
      setAvatarName("");
      setSaveState("success");
    }, 50);
  }

  function cancel() {
    setDisplayName(savedName);
    setDraftLocale(locale);
    setAvatarName("");
    setAvatarError("");
    setSaveState("cancelled");
  }

  return (
    <section className="settings-screen" aria-labelledby="settings-title">
      <div className="settings-topline">
        <div>
          Workspace <span>/</span> <strong>Personal Settings</strong>
        </div>
        <div className="settings-user">
          <span className="status-pill">{statusLabel(saveState, hasUnsavedChanges)}</span>
          <span>{user.email}</span>
        </div>
      </div>
      <header className="settings-hero">
        <div>
          <h2 id="settings-title">Personal Settings</h2>
          <p>Profile, avatar, language, theme, and saved preference states.</p>
        </div>
        <div className="auth-actions end">
          <button type="button" onClick={cancel}>
            Cancel
          </button>
          <button className="primary-button" type="button" onClick={save} disabled={saveState === "saving"}>
            {saveState === "saving" ? (
              <>
                <span className="spinner" aria-hidden="true" />
                Saving...
              </>
            ) : (
              "Save changes"
            )}
          </button>
        </div>
      </header>

      <div className="settings-content">
        <section className="settings-grid">
          <div className="panel settings-card">
            <h3>Profile</h3>
            <label>
              Display name
              <input
                className={saveState === "failure" && displayName.trim().length === 0 ? "field-error" : undefined}
                aria-invalid={saveState === "failure" && displayName.trim().length === 0}
                aria-describedby={
                  saveState === "failure" && displayName.trim().length === 0 ? "display-name-error" : undefined
                }
                value={displayName}
                onChange={(event) => {
                  setDisplayName(event.target.value);
                  markUnsaved();
                }}
              />
            </label>
            {saveState === "failure" && displayName.trim().length === 0 ? (
              <span className="helper err" id="display-name-error">
                Display name is required.
              </span>
            ) : null}
            <label>
              Email
              <input readOnly value={user.email} />
            </label>
            <div className="avatar-row">
              <div className="avatar">{initials}</div>
              <label className="dropzone">
                <strong>Upload avatar</strong>
                <span>PNG, JPG, or WebP. Maximum file size is 5 MB.</span>
                <input
                  aria-label="Upload avatar"
                  type="file"
                  accept="image/png,image/jpeg,image/webp"
                  onChange={(event) => onAvatarChange(event.target.files?.[0])}
                />
                <small>{avatarName || "No file selected"}</small>
              </label>
            </div>
            {avatarError ? (
              <div className="callout error" role="alert">
                {avatarError}
              </div>
            ) : null}
          </div>

          <div className="panel settings-card">
            <h3>Theme</h3>
            <div className="segmented" role="group" aria-label="Theme selection">
              {(["light", "dark", "system"] as ThemeMode[]).map((mode) => (
                <button
                  key={mode}
                  className={theme === mode ? "segment active" : "segment"}
                  type="button"
                  onClick={() => {
                    setTheme(mode);
                  }}
                >
                  {mode[0].toUpperCase() + mode.slice(1)}
                </button>
              ))}
            </div>
            <h3>Save status</h3>
            <div className="stack">
              {saveState === "saving" ? (
                <div className="stack" aria-busy="true" aria-label="Saving">
                  <span className="spinner" aria-hidden="true" />
                  <span className="skeleton" />
                </div>
              ) : null}
              {saveState === "success" ? (
                <div className="callout success">Settings saved successfully.</div>
              ) : null}
              {saveState === "failure" ? (
                <div className="callout error">Save failed. Try again.</div>
              ) : null}
              {saveState === "cancelled" ? <div className="callout">Changes were cancelled.</div> : null}
            </div>
          </div>
        </section>

        <section className="panel settings-card">
          <h3>Language</h3>
          <div className="language-grid" role="radiogroup" aria-label="Product language">
            {languages.map((language) => (
              <button
                key={language.value}
                className={draftLocale === language.value ? "language-option active" : "language-option"}
                dir={language.dir}
                role="radio"
                aria-checked={draftLocale === language.value}
                type="button"
                onClick={() => {
                  setDraftLocale(language.value);
                  markUnsaved();
                }}
              >
                <b>{language.label}</b>
                <span>{language.value}</span>
              </button>
            ))}
          </div>
        </section>
      </div>
    </section>
  );
}

function displayNameFromEmail(email: string) {
  return email.split("@")[0].replace(/[._-]+/g, " ");
}

function statusLabel(saveState: SaveState, hasUnsavedChanges: boolean) {
  if (saveState === "saving") {
    return "Saving";
  }
  if (hasUnsavedChanges || saveState === "unsaved") {
    return "Unsaved changes";
  }
  if (saveState === "success") {
    return "Saved";
  }
  if (saveState === "failure") {
    return "Failed";
  }
  if (saveState === "cancelled") {
    return "Cancelled";
  }
  return "Saved";
}
