import { createContext, useContext } from 'react';

import type { ApiClient } from '@shared/api/client';

export type UserRole = 'admin' | 'user';

export interface SignedInUser {
  id: string;
  email: string;
  display_name: string;
  role: UserRole;
}

export interface AccountLockDetails {
  email: string;
  locked_at: string;
  failed_attempts: string;
  unlocks_at: string;
}

export type SignInResult =
  | { kind: 'signed_in' }
  | { kind: 'invalid_credentials'; message: string }
  | { kind: 'account_inactive'; message: string }
  | { kind: 'account_locked'; lock: AccountLockDetails }
  | { kind: 'unavailable'; message: string };

export interface SessionContextValue {
  /** `null` while the stored token is still being checked against the backend. */
  user: SignedInUser | null;
  status: 'loading' | 'signed_in' | 'signed_out';
  client: ApiClient;
  signIn: (email: string, password: string) => Promise<SignInResult>;
  signOut: () => Promise<void>;
  updateUser: (patch: Partial<SignedInUser>) => void;
}

export const SessionContext = createContext<SessionContextValue | null>(null);

export function useSession(): SessionContextValue {
  const value = useContext(SessionContext);
  if (!value) {
    throw new Error('useSession must be used inside SessionProvider');
  }
  return value;
}

/**
 * Convenience for hiding admin-only affordances.
 *
 * This is presentation only. The backend rejects an unauthorized call regardless of
 * what the UI shows (NFR-SEC-001).
 */
export function useIsAdmin(): boolean {
  return useSession().user?.role === 'admin';
}
