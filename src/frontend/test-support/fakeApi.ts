/** Test-only HTTP double for the shared API client. */

import { ApiClient } from '@shared/api/client';
import { getSessionToken } from '@shared/session/tokenStore';

export interface FakeRoute {
  status?: number;
  body?: unknown;
}

export type FakeRoutes = Record<string, FakeRoute | (() => FakeRoute)>;

export interface FakeApi {
  client: ApiClient;
  calls: { path: string; method: string; body: unknown; authorization: string | null }[];
}

/** Keys are `"<METHOD> <path>"`, for example `"POST /api/auth/login"`. */
export function createFakeApi(routes: FakeRoutes): FakeApi {
  const calls: FakeApi['calls'] = [];

  const fetchImpl: typeof fetch = (input, init) => {
    const path = String(input);
    const method = (init?.method ?? 'GET').toUpperCase();
    const headers = new Headers(init?.headers);
    calls.push({
      path,
      method,
      body: init?.body ? JSON.parse(String(init.body)) : undefined,
      authorization: headers.get('Authorization'),
    });

    const entry = routes[`${method} ${path}`];
    if (!entry) {
      return Promise.resolve(
        new Response(JSON.stringify({ status: 'processing_failure', message: 'no route' }), {
          status: 404,
          headers: { 'Content-Type': 'application/json' },
        }),
      );
    }

    const resolved = typeof entry === 'function' ? entry() : entry;
    return Promise.resolve(
      new Response(JSON.stringify(resolved.body ?? {}), {
        status: resolved.status ?? 200,
        headers: { 'Content-Type': 'application/json' },
      }),
    );
  };

  return { client: new ApiClient({ fetchImpl, getSessionToken }), calls };
}

export const SIGNED_IN_ADMIN = {
  id: 'admin-1',
  email: 'wei.chen@example.com',
  display_name: 'Wei Chen',
  role: 'admin',
} as const;

export const SIGNED_IN_USER = {
  id: 'user-1',
  email: 'viewer.lee@example.com',
  display_name: 'Viewer Lee',
  role: 'user',
} as const;
