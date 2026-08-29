import { expect, test } from '@playwright/test';

/**
 * STS-TC-E2E-004 - file upload, field coverage, and soft delete workflow.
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

test('a signed-in user can upload a file, see coverage, and confirm a soft delete', async ({ page }) => {
  await page.goto('/login');
  await signIn(page);
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();

  await page.getByRole('link', { name: 'Upload' }).click();
  await expect(page.getByRole('heading', { name: 'File Upload' })).toBeVisible();
  await page.getByRole('radio', { name: 'Issue' }).click();
  await page.locator('input[type="file"]').setInputFiles({
    name: 'ISS-20260701-004.md',
    mimeType: 'text/markdown',
    buffer: Buffer.from(FULL_DOC),
  });
  await expect(page.getByText('Ready for Search')).toBeVisible();
  await expect(page.getByText('15 / 15 fields parsed')).toBeVisible();
  await expect(page.getByText('Upload', { exact: true })).toBeVisible();
  await expect(page.getByText('Parsing', { exact: true })).toBeVisible();
  await expect(page.getByText('Indexing', { exact: true })).toBeVisible();
  await expect(page.getByText('Ready', { exact: true })).toBeVisible();

  await page.getByRole('link', { name: 'Files' }).click();
  await expect(page.getByRole('heading', { name: 'File List' })).toBeVisible();
  await page.getByRole('button', { name: 'View ISS-20260701-004.md details' }).click();
  const details = page.getByRole('dialog', { name: 'File Details' });
  await expect(details).toBeVisible();
  await expect(details.getByText('15 / 15 fields are populated.')).toBeVisible();
  await expect(details.getByText('ISS-20260701-004.md').first()).toBeVisible();

  await details.getByRole('button', { name: 'Delete file' }).click();
  const confirm = page.getByRole('dialog', { name: 'Delete this file?' });
  await expect(confirm).toBeVisible();
  await confirm.getByRole('button', { name: 'Delete file' }).click();
  await expect(page.getByText('File deleted. It remains recoverable for 30 days.')).toBeVisible();
  await expect(page.getByRole('button', { name: 'View ISS-20260701-004.md details' })).toHaveCount(0);
});
