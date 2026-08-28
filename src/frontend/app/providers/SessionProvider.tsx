import { useCallback, useEffect, useMemo, useState, type ReactNode } from 'react';

import { ApiError, apiClient, type ApiClient } from '@shared/api/client';
import {
  SessionContext,
  type SessionContextValue,
  type SignedInUser,
  type SignInResult,
} from '@shared/session/sessionContext';
import { clearSessionToken, getSessionToken, setSessionToken } from '@shared/session/tokenStore';

import { failureReasonOf, lockDetailsOf, login, logout, readSession } from '@features/auth/authApi';

export interface SessionProviderProps {
  children: ReactNode;
  /** Injectable for tests; production uses the shared `apiClient`. */
  client?: ApiClient;
  initialUser?: SignedInUser | null;
}

export function SessionProvider({ children, client, initialUser }: SessionProviderProps) {
  const resolvedClient = client ?? apiClient;
  const [user, setUser] = useState<SignedInUser | null>(initialUser ?? null);
  const [status, setStatus] = useState<SessionContextValue['status']>(() => {
    if (initialUser !== undefined) {
      return initialUser ? 'signed_in' : 'signed_out';
    }
    return getSessionToken() ? 'loading' : 'signed_out';
  });

  // A stored token is only a claim. It is worth nothing until the backend confirms the
  // account is still active, so the shell stays in `loading` until it answers.
  useEffect(() => {
    if (status !== 'loading') {
      return;
    }
    let cancelled = false;
    readSession(resolvedClient)
      .then((confirmed) => {
        if (!cancelled) {
          setUser(confirmed);
          setStatus('signed_in');
        }
      })
      .catch(() => {
        if (!cancelled) {
          clearSessionToken();
          setUser(null);
          setStatus('signed_out');
        }
      });
    return () => {
      cancelled = true;
    };
  }, [status, resolvedClient]);

  const signIn = useCallback(
    async (email: string, password: string): Promise<SignInResult> => {
      try {
        const session = await login(email, password, resolvedClient);
        setSessionToken(session.token);
        setUser(session.user);
        setStatus('signed_in');
        return { kind: 'signed_in' };
      } catch (error) {
        const lock = lockDetailsOf(error);
        if (lock) {
          return { kind: 'account_locked', lock };
        }
        const reason = failureReasonOf(error);
        if (reason === 'account_inactive') {
          return {
            kind: 'account_inactive',
            message: 'This account is not active. Contact an administrator.',
          };
        }
        if (reason === 'invalid_credentials') {
          return { kind: 'invalid_credentials', message: 'Incorrect email or password.' };
        }
        return {
          kind: 'unavailable',
          message:
            error instanceof ApiError
              ? error.envelope.message
              : 'Sign in is currently unavailable.',
        };
      }
    },
    [resolvedClient],
  );

  const signOut = useCallback(async () => {
    try {
      await logout(resolvedClient);
    } finally {
      clearSessionToken();
      setUser(null);
      setStatus('signed_out');
    }
  }, [resolvedClient]);

  const updateUser = useCallback((patch: Partial<SignedInUser>) => {
    setUser((current) => (current ? { ...current, ...patch } : current));
  }, []);

  const value = useMemo<SessionContextValue>(
    () => ({ user, status, client: resolvedClient, signIn, signOut, updateUser }),
    [user, status, resolvedClient, signIn, signOut, updateUser],
  );

  return <SessionContext value={value}>{children}</SessionContext>;
}
