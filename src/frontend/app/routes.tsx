import { Navigate, Route, Routes } from 'react-router-dom';
import type { ReactNode } from 'react';

import { AuditLogPage } from '@features/admin/AuditLogPage';
import { SmtpSettingsPage } from '@features/admin/SmtpSettingsPage';
import { UserManagementPage } from '@features/admin/UserManagementPage';
import { AccountLockedPage } from '@features/auth/AccountLockedPage';
import { ForbiddenPage } from '@features/auth/ForbiddenPage';
import { LogoutConfirmationPage } from '@features/auth/LogoutConfirmationPage';
import { SignInPage } from '@features/auth/SignInPage';
import { FileListPage } from '@features/files/FileListPage';
import { FileUploadPage } from '@features/files/FileUploadPage';
import { SearchPage } from '@features/search/SearchPage';
import { ChatHistoryPage } from '@features/feedback/ChatHistoryPage';
import { FeedbackHistoryPage } from '@features/feedback/FeedbackHistoryPage';
import { PersonalSettingsPage } from '@features/settings/PersonalSettingsPage';
import { useIsAdmin, useSession } from '@shared/session/sessionContext';

import { AuthenticatedLayout } from './layouts/AuthenticatedLayout';
import { UnauthenticatedLayout } from './layouts/UnauthenticatedLayout';

/**
 * Feature screens for Settings, Files, Search, and Feedback are mounted under these two
 * layouts by T04-T07.
 *
 * Route protection here is a user-experience affordance. Every protected operation is
 * still authorized on the backend, which is the only authority (CAS-CON-003).
 */
export function AppRoutes() {
  const { status } = useSession();

  if (status === 'loading') {
    return (
      <div className="centered-shell">
        <p role="status">Restoring your session…</p>
      </div>
    );
  }

  return (
    <Routes>
      {status === 'signed_in' ? (
        <Route element={<AuthenticatedLayout />}>
          <Route index element={<SearchPage />} />
          <Route path="/history" element={<ChatHistoryPage />} />
          <Route path="/files" element={<FileListPage />} />
          <Route path="/upload" element={<FileUploadPage />} />
          <Route path="/users" element={<RequireAdmin><UserManagementPage /></RequireAdmin>} />
          <Route path="/audit" element={<RequireAdmin><AuditLogPage /></RequireAdmin>} />
          <Route path="/feedback" element={<FeedbackHistoryPage />} />
          <Route path="/smtp" element={<RequireAdmin><SmtpSettingsPage /></RequireAdmin>} />
          <Route path="/settings" element={<PersonalSettingsPage />} />
          <Route path="/logout" element={<LogoutConfirmationPage />} />
          <Route path="/forbidden" element={<ForbiddenPage />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      ) : (
        <Route element={<UnauthenticatedLayout />}>
          <Route path="/login" element={<SignInPage />} />
          <Route path="/account-locked" element={<AccountLockedPage />} />
          <Route path="*" element={<Navigate to="/login" replace />} />
        </Route>
      )}
    </Routes>
  );
}

function RequireAdmin({ children }: { children: ReactNode }) {
  if (!useIsAdmin()) {
    return <Navigate to="/forbidden" replace />;
  }
  return children;
}

