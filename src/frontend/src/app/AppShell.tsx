import { useMemo, useState } from "react";

import {
  AccountLockedScreen,
  LoginScreen,
  LogoutConfirmation,
  type AuthUser,
} from "../features/auth/AuthScreens";
import { ForbiddenScreen, resolveRouteAccess } from "../features/auth/RouteGuards";
import { AuditLogScreen } from "../features/admin/audit/AuditLogScreen";
import { LLMSettingsScreen } from "../features/admin/llm/LLMSettingsScreen";
import { SmtpSettingsScreen } from "../features/admin/smtp/SmtpSettingsScreen";
import { UserManagementScreen } from "../features/admin/users/UserManagementScreen";
import { FileUploadScreen } from "../features/files/upload/FileUploadScreen";
import { FileListScreen } from "../features/files/list/FileListScreen";
import { IssueTraceChatScreen } from "../features/search/chat/IssueTraceChatScreen";
import { ChatHistoryScreen } from "../features/feedback/history/ChatHistoryScreen";
import { FeedbackHistoryScreen } from "../features/feedback/issues/FeedbackHistoryScreen";
import { PersonalSettingsScreen } from "../features/settings/PersonalSettingsScreen";
import { useAppSettings, type Locale } from "./providers";
import { useTheme } from "../shared/theme/useTheme";

type Route =
  | "login"
  | "locked"
  | "logout"
  | "search"
  | "files"
  | "upload"
  | "history"
  | "feedback"
  | "users"
  | "audit"
  | "smtp"
  | "llm"
  | "settings";

const publicRoutes: Route[] = ["login"];
const routeRequirements: Partial<Record<Route, AuthUser["role"]>> = {
  users: "admin",
  audit: "admin",
  smtp: "admin",
  llm: "admin",
};

const localeLabels: Record<Locale, string> = {
  "en-US": "English",
  "zh-TW": "繁體中文",
  "zh-CN": "简体中文",
  "ja-JP": "日本語",
  "ko-KR": "한국어",
  "fr-FR": "Français",
  "es-ES": "Español",
  ru: "Русский",
  ar: "العربية",
};

export function AppShell() {
  const { locale, setLocale, conversationContext, setConversationContext } = useAppSettings();
  const { theme, setTheme } = useTheme();
  const [route, setRoute] = useState<Route>("search");
  const [user, setUser] = useState<AuthUser | null>(null);
  const [lockedDetails, setLockedDetails] = useState<{
    email: string;
    lockedAt: string;
    failedAttempts: number;
    unlocksAt: string;
  } | null>(null);

  const isPublicRoute = publicRoutes.includes(route);
  const authenticated = user !== null;
  const access = resolveRouteAccess(
    { route, public: isPublicRoute || route === "locked", requiredRole: routeRequirements[route] },
    user,
  );
  const routeBlocked = access.state === "login_required";
  const routeForbidden = access.state === "forbidden";
  const activeRoute = routeBlocked ? "login" : route;

  const navItems = useMemo(
    () => [
      { route: "search" as const, label: "Search" },
      { route: "files" as const, label: "Files" },
      { route: "upload" as const, label: "Upload" },
      { route: "history" as const, label: "History" },
      { route: "feedback" as const, label: "Feedback" },
      { route: "users" as const, label: "Users", adminOnly: true },
      { route: "audit" as const, label: "Audit", adminOnly: true },
      { route: "smtp" as const, label: "SMTP", adminOnly: true },
      { route: "llm" as const, label: "LLM", adminOnly: true },
      { route: "settings" as const, label: "Settings" },
    ],
    [],
  );
  const visibleNavItems = navItems.filter((item) => !item.adminOnly || user?.role === "admin");

  return (
    <div className="app-shell">
      <aside className="side-nav" aria-label="Main navigation">
        <div className="brand" aria-label="Software Issue Assistant">
          SIA
        </div>
        {visibleNavItems.map((item) => (
          <button
            key={item.route}
            className={route === item.route ? "nav-item active" : "nav-item"}
            onClick={() => setRoute(item.route)}
            type="button"
          >
            {item.label}
          </button>
        ))}
      </aside>

      <main className="workspace">
        <header className="topbar">
          <div>
            <h1>Software Issue Assistant</h1>
            <p>Evidence-backed support consultation shell</p>
          </div>
          <div className="topbar-actions">
            <select
              aria-label="Language"
              value={locale}
              onChange={(event) => setLocale(event.target.value as Locale)}
            >
              {Object.entries(localeLabels).map(([value, label]) => (
                <option key={value} value={value}>
                  {label}
                </option>
              ))}
            </select>
            <select
              aria-label="Theme"
              value={theme}
              onChange={(event) => setTheme(event.target.value as "light" | "dark" | "system")}
            >
              <option value="light">Light</option>
              <option value="dark">Dark</option>
              <option value="system">System</option>
            </select>
            <button type="button" onClick={() => setRoute(authenticated ? "logout" : "login")}>
              {authenticated ? "Sign out" : "Sign in"}
            </button>
          </div>
        </header>

        {routeBlocked ? (
          <section className="panel" role="alert">
            <h2>Authentication required</h2>
            <p>Public routes remain available; protected routes require a valid session.</p>
          </section>
        ) : null}

        {activeRoute === "login" ? (
          <LoginScreen
            onLogin={(nextUser) => {
              setUser(nextUser);
              setRoute("search");
            }}
            onLocked={(details) => {
              setLockedDetails(details);
              setRoute("locked");
            }}
          />
        ) : null}

        {routeForbidden && user ? (
          <ForbiddenScreen
            currentEmail={user.email}
            currentRole={access.currentRole}
            requiredRole={access.requiredRole}
            onBack={() => setRoute("search")}
          />
        ) : null}

        {activeRoute === "logout" && user && !routeForbidden ? (
          <LogoutConfirmation
            user={user}
            onCancel={() => setRoute("search")}
            onConfirm={() => {
              setUser(null);
              setRoute("login");
            }}
          />
        ) : null}

        {activeRoute === "locked" && lockedDetails && !routeForbidden ? (
          <AccountLockedScreen
            details={lockedDetails}
            onBack={() => {
              setLockedDetails(null);
              setRoute("login");
            }}
          />
        ) : null}

        {activeRoute === "search" && !routeForbidden ? (
          <IssueTraceChatScreen
            conversationContext={conversationContext}
            onConversationContextChange={setConversationContext}
          />
        ) : null}

        {activeRoute === "files" && !routeForbidden ? <FileListScreen /> : null}

        {activeRoute === "upload" && !routeForbidden ? <FileUploadScreen /> : null}

        {activeRoute === "history" && !routeForbidden ? <ChatHistoryScreen /> : null}

        {activeRoute === "feedback" && !routeForbidden ? <FeedbackHistoryScreen /> : null}

        {activeRoute === "users" && !routeForbidden ? <UserManagementScreen user={user} /> : null}

        {activeRoute === "audit" && !routeForbidden ? <AuditLogScreen /> : null}

        {activeRoute === "smtp" && !routeForbidden ? <SmtpSettingsScreen user={user} /> : null}

        {activeRoute === "llm" && !routeForbidden ? <LLMSettingsScreen user={user} /> : null}

        {activeRoute === "settings" && user && !routeForbidden ? (
          <PersonalSettingsScreen user={user} />
        ) : null}
      </main>
    </div>
  );
}
