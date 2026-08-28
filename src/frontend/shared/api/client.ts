/**
 * The single boundary through which the frontend reaches the backend
 * (docs/specs/cas.md CAS-INT-001, docs/specs/css.md PK-FE-002).
 *
 * Feature endpoints are added by T02-T07. T01 provides the transport, the session token
 * hook, and the shared error envelope shape only.
 */

import { getSessionToken } from '@shared/session/tokenStore';

export const API_BASE_PATH = '/api';

/** Mirrors app.domain.results.OutcomeStatus on the backend. */
export type ApiFailureStatus =
  | 'validation_failure'
  | 'authentication_failure'
  | 'authorization_failure'
  | 'processing_failure'
  | 'mail_failure'
  | 'ai_unavailable';

export interface ApiErrorEnvelope {
  status: ApiFailureStatus;
  message: string;
  details: Record<string, string>;
}

export class ApiError extends Error {
  readonly httpStatus: number;
  readonly envelope: ApiErrorEnvelope;

  constructor(httpStatus: number, envelope: ApiErrorEnvelope) {
    super(envelope.message);
    this.name = 'ApiError';
    this.httpStatus = httpStatus;
    this.envelope = envelope;
  }
}

export interface ApiClientOptions {
  basePath?: string;
  fetchImpl?: typeof fetch;
  getSessionToken?: () => string | null;
}

export interface RequestOptions {
  method?: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';
  body?: unknown;
  signal?: AbortSignal;
}

export class ApiClient {
  private readonly basePath: string;
  private readonly fetchImpl: typeof fetch;
  private readonly getSessionToken: () => string | null;

  constructor(options: ApiClientOptions = {}) {
    this.basePath = options.basePath ?? API_BASE_PATH;
    this.fetchImpl = options.fetchImpl ?? globalThis.fetch.bind(globalThis);
    this.getSessionToken = options.getSessionToken ?? (() => null);
  }

  async request<T>(path: string, options: RequestOptions = {}): Promise<T> {
    const headers = new Headers({ Accept: 'application/json' });
    const token = this.getSessionToken();
    if (token) {
      headers.set('Authorization', `Bearer ${token}`);
    }
    if (options.body !== undefined) {
      headers.set('Content-Type', 'application/json');
    }

    const requestInit: RequestInit = {
      method: options.method ?? 'GET',
      headers,
    };
    if (options.body !== undefined) {
      requestInit.body = JSON.stringify(options.body);
    }
    if (options.signal) {
      requestInit.signal = options.signal;
    }

    const response = await this.fetchImpl(`${this.basePath}${path}`, requestInit);

    if (!response.ok) {
      throw new ApiError(response.status, await readErrorEnvelope(response));
    }

    return (await response.json()) as T;
  }

    async upload<T>(path: string, body: FormData, signal?: AbortSignal): Promise<T> {
    const headers = new Headers({ Accept: 'application/json' });
    const token = this.getSessionToken();
    if (token) {
      headers.set('Authorization', `Bearer ${token}`);
    }
    const requestInit: RequestInit = { method: 'POST', headers, body };
    if (signal) {
      requestInit.signal = signal;
    }
    const response = await this.fetchImpl(`${this.basePath}${path}`, requestInit);
    if (!response.ok) {
      throw new ApiError(response.status, await readErrorEnvelope(response));
    }
    return (await response.json()) as T;
  }
}

async function readErrorEnvelope(response: Response): Promise<ApiErrorEnvelope> {
  try {
    const body = (await response.json()) as Partial<ApiErrorEnvelope>;
    return {
      status: body.status ?? 'processing_failure',
      message: body.message ?? response.statusText,
      details: body.details ?? {},
    };
  } catch {
    return { status: 'processing_failure', message: response.statusText, details: {} };
  }
}

export const apiClient = new ApiClient({ getSessionToken });
