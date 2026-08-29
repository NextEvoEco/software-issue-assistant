import { expect, test } from '@playwright/test';

/**
 * STS-TC-E2E-006 - feedback, Chat History, New Issue, and Feedback History.
 * Also covers the feedback-derived half of STS-TC-E2E-005.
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

test('a signed-in user can rate an answer, create a New Issue, and inspect history', async ({ page }) => {
  await page.goto('/login');
  await signIn(page);
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();

  await page.getByRole('link', { name: 'Upload' }).click();
  await page.getByRole('radio', { name: 'Issue' }).click();
  await page.locator('input[type="file"]').setInputFiles({
    name: 'ISS-feedback-e2e.md',
    mimeType: 'text/markdown',
    buffer: Buffer.from(FULL_DOC),
  });
  await expect(page.getByText('Ready for Search')).toBeVisible();

  await page.getByRole('link', { name: 'Search' }).click();
  await page.getByLabel('Support question').fill(
    'the checkout API returns 502 during peak load after cluster failover',
  );
  await page.getByRole('button', { name: 'Search' }).click();
  await expect(page.getByText(/Confidence/)).toBeVisible();

  await expect(page.getByRole('button', { name: 'Submit Feedback' })).toBeDisabled();
  await page.getByRole('button', { name: '4 stars' }).click();
  await page.getByRole('button', { name: 'Helpful' }).click();
  await page.getByLabel('Comment (optional)').fill('Need a clearer verification step');
  await page.getByRole('button', { name: 'Submit Feedback' }).click();
  await expect(page.getByText(/Saved as 8.0 \/ 10/)).toBeVisible();
  await expect(page.getByText(/Self-evaluation/)).toBeVisible();

  await page.getByRole('button', { name: 'Create New Issue' }).click();
  await page.getByRole('button', { name: 'Save New Issue' }).click();
  await expect(page.getByText(/Issue ISS-/)).toBeVisible();

  await page.getByRole('link', { name: 'Chat History' }).click();
  await expect(page.getByRole('heading', { name: 'Chat History' })).toBeVisible();
  await expect(page.getByText('8.0 / 10')).toBeVisible();
  await expect(page.getByText('New issues created')).toBeVisible();

  await page.getByRole('link', { name: 'Feedback History' }).click();
  await expect(page.getByRole('heading', { name: 'Feedback History' })).toBeVisible();
  await page.getByRole('button', { name: 'Apply filters' }).click();
  await page.getByRole('button', { name: /View feedback ISS-/ }).click();
  await expect(page.getByRole('heading', { name: 'Feedback Details' })).toBeVisible();
  await expect(page.getByText(/\/ 15 fields are populated/)).toBeVisible();
  await expect(page.getByText('issue', { exact: true })).toBeVisible();
});
