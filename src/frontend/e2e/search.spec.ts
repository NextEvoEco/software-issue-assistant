import { expect, test } from '@playwright/test';

/**
 * STS-TC-E2E-005 - Problem Trace search, clarification, answer, and inline trace.
 */

const USER = 'operator.e2e@example.com';
const PASSWORD = 'e2e-correct-horse-battery';

const FULL_DOC = [
  'problem_description: cluster failover during peak load',
  'observed_symptoms: 502 from the API gateway',
  'problem_determination_method: correlated pod restarts',
  'special_environment: staging with injected latency',
  'dependencies: redis and postgres',
  'suspected_cause: connection pool exhaustion',
  'confirmed_cause: max connections reached',
  'affected_version: 2.4.1',
  'impact: checkout unavailable',
  'missing_information: none',
  'solution: raise pool size and add backoff',
  'workaround: restart the pooler',
  'verification: load test passed',
  'fixed_version: 2.4.2',
  'decision: ship the pool change',
].join('\n');

async function signIn(page: import('@playwright/test').Page) {
  await page.getByLabel('Email').fill(USER);
  await page.getByLabel('Password').fill(PASSWORD);
  await page.getByRole('button', { name: 'Sign in' }).click();
}

test('a signed-in user can clarify, retrieve a structured answer, and toggle trace', async ({ page }) => {
  await page.goto('/login');
  await signIn(page);
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();

  await page.getByRole('link', { name: 'Upload' }).click();
  await page.getByRole('radio', { name: 'Issue' }).click();
  await page.locator('input[type="file"]').setInputFiles({
    name: 'ISS-20260701-004.md',
    mimeType: 'text/markdown',
    buffer: Buffer.from(FULL_DOC),
  });
  await expect(page.getByText('Ready for Search')).toBeVisible();

  await page.getByRole('link', { name: 'Search' }).click();
  await page.getByLabel('Support question').fill('help');
  await page.getByRole('button', { name: 'Search' }).click();
  await expect(page.getByText('Clarification needed')).toBeVisible();
  await page.getByRole('button', { name: 'Skip clarification' }).click();

  await page.getByLabel('Support question').fill(
    'the checkout API returns 502 during peak load after cluster failover',
  );
  await page.getByRole('button', { name: 'Search' }).click();
  await expect(page.getByText(/Confidence/)).toBeVisible();
  await expect(page.getByText('problem_description')).toBeVisible();
  await expect(page.getByText('Cause & Scope')).toBeVisible();
  await page.getByRole('button', { name: 'Show trace' }).click();
  await expect(page.getByText(/ISS-20260701-004.md/).first()).toBeVisible();
  await page.getByRole('button', { name: 'Hide trace' }).click();
});
