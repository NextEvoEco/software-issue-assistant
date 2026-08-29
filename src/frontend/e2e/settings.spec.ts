import { expect, test } from '@playwright/test';

/**
 * STS-TC-E2E-003 - personal settings workflow: dirty leave, save, RTL, theme persist.
 */

const USER = 'operator.e2e@example.com';
const PASSWORD = 'e2e-correct-horse-battery';

async function signIn(page: import('@playwright/test').Page) {
  await page.getByLabel('Email').fill(USER);
  await page.getByLabel('Password').fill(PASSWORD);
  await page.getByRole('button', { name: 'Sign in' }).click();
}

test('a signed-in user can edit settings, see a dirty warning, and persist language and theme', async ({
  page,
}) => {
  await page.goto('/login');
  await signIn(page);
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();

  await page.getByRole('link', { name: 'Settings' }).click();
  await expect(page.getByRole('heading', { name: 'Personal Settings' })).toBeVisible();
  await expect(page.getByLabel('Email')).toHaveValue(USER);

  await page.getByLabel('Display name').fill('Operator E2E');
  await expect(page.getByText('Unsaved changes')).toBeVisible();

  await page.getByRole('link', { name: 'Search' }).click();
  const leave = page.getByRole('dialog', { name: 'Unsaved changes' });
  await expect(leave).toBeVisible();
  await leave.getByRole('button', { name: 'Stay on page' }).click();
  await expect(page.getByRole('heading', { name: 'Personal Settings' })).toBeVisible();

  await page.getByRole('radio', { name: /Arabic/ }).click();
  await expect(page.locator('html')).toHaveAttribute('dir', 'rtl');
  await page.getByRole('button', { name: 'Dark' }).click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');

  await page.getByRole('button', { name: 'Save changes' }).click();
  await expect(page.getByText('Settings saved successfully.')).toBeVisible();

  await page.reload();
  await expect(page.getByRole('heading', { name: 'Personal Settings' })).toBeVisible();
  await expect(page.getByLabel('Display name')).toHaveValue('Operator E2E');
  await expect(page.locator('html')).toHaveAttribute('dir', 'rtl');
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
});
