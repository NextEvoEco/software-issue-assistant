/**
 * Holds the current JWT for the API client.
 *
 * The SPA has exactly one signed-in user at a time, so a module-level holder is the
 * honest model. It exists so `apiClient` can attach the bearer header without every
 * feature threading a token through its call sites.
 */

const STORAGE_KEY = 'sia.session-token';

let currentToken: string | null = null;

export function getSessionToken(): string | null {
  if (currentToken === null) {
    currentToken = globalThis.localStorage?.getItem(STORAGE_KEY) ?? null;
  }
  return currentToken;
}

export function setSessionToken(token: string): void {
  currentToken = token;
  globalThis.localStorage?.setItem(STORAGE_KEY, token);
}

export function clearSessionToken(): void {
  currentToken = null;
  globalThis.localStorage?.removeItem(STORAGE_KEY);
}
