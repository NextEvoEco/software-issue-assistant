import { describe, expect, it, vi } from 'vitest';

import { ApiClient, ApiError } from './client';

function jsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  });
}

function stubFetch(response: () => Response) {
  return vi.fn<typeof fetch>(() => Promise.resolve(response()));
}

describe('ApiClient', () => {
  it('prefixes requests with the API base path', async () => {
    const fetchImpl = stubFetch(() => jsonResponse({ ok: true }));
    const client = new ApiClient({ fetchImpl });

    await client.request('/health');

    expect(fetchImpl).toHaveBeenCalledOnce();
    expect(fetchImpl.mock.calls[0]?.[0]).toBe('/api/health');
  });

  it('attaches the session token when one is available', async () => {
    const fetchImpl = stubFetch(() => jsonResponse({}));
    const client = new ApiClient({ fetchImpl, getSessionToken: () => 'token-value' });

    await client.request('/health');

    const init = fetchImpl.mock.calls[0]?.[1];
    expect(new Headers(init?.headers).get('Authorization')).toBe('Bearer token-value');
  });

  it('raises the shared error envelope on a failure response', async () => {
    const fetchImpl = stubFetch(() =>
      jsonResponse(
        { status: 'authorization_failure', message: 'forbidden', details: { role: 'user' } },
        403,
      ),
    );
    const client = new ApiClient({ fetchImpl });

    const error = await client.request('/admin').catch((caught: unknown) => caught);

    expect(error).toBeInstanceOf(ApiError);
    expect((error as ApiError).httpStatus).toBe(403);
    expect((error as ApiError).envelope.status).toBe('authorization_failure');
    expect((error as ApiError).envelope.details).toEqual({ role: 'user' });
  });

  it('falls back to a processing failure when the body is not an envelope', async () => {
    const fetchImpl = stubFetch(
      () => new Response('gateway down', { status: 502, statusText: 'Bad Gateway' }),
    );
    const client = new ApiClient({ fetchImpl });

    const error = (await client.request('/health').catch((caught: unknown) => caught)) as ApiError;

    expect(error.envelope.status).toBe('processing_failure');
    expect(error.envelope.message).toBe('Bad Gateway');
  });
});
