import { expect, test } from '@playwright/test';

/**
 * STS-TC-E2E-002 - admin account management and SMTP settings workflow.
 */

const ADMIN = 'wei.chen@example.com';
const PASSWORD = 'e2e-correct-horse-battery';

async function signIn(page: import('@playwright/test').Page, email: string, password: string) {
  await page.getByLabel('Email').fill(email);
  await page.getByLabel('Password').fill(password);
  await page.getByRole('button', { name: 'Sign in' }).click();
}

test('admin can list accounts, confirm a create, and open audit and smtp', async ({ page }) => {
  await page.goto('/login');
  await signIn(page, ADMIN, PASSWORD);
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();

  await page.getByRole('link', { name: 'Users' }).click();
  await expect(page.getByRole('heading', { name: 'User Management' })).toBeVisible();
  await expect(page.getByText('Total users')).toBeVisible();
  await expect(page.getByRole('row', { name: new RegExp(ADMIN) })).toBeVisible();

  await page.getByRole('button', { name: 'Add User' }).click();
  const create = page.getByRole('dialog', { name: 'Add New User' });
  await create.getByLabel('Email').fill('created.e2e@example.com');
  await create.getByLabel('Password').fill('temporary-e2e');
  await create.getByRole('button', { name: 'Create User' }).click();
  await page.getByRole('dialog', { name: 'Confirm this change' }).getByRole('button', { name: 'Confirm' }).click();
  await expect(page.getByRole('row', { name: /created\.e2e@example\.com/ })).toBeVisible();

  await page.getByRole('link', { name: 'Audit Log' }).click();
  await expect(page.getByRole('heading', { name: 'Audit Log' })).toBeVisible();
  await expect(page.getByText('account created', { exact: false }).first()).toBeVisible();

  await page.getByRole('link', { name: 'SMTP' }).click();
  await expect(page.getByRole('heading', { name: 'SMTP Settings' })).toBeVisible();
  await page.getByLabel('Host').fill('smtp.invalid.example');
  await page.getByRole('button', { name: 'Save settings' }).click();
  await page.getByRole('button', { name: 'Test connection' }).click();
  await expect(page.getByRole('alert')).toBeVisible();
});

test('a user-role account cannot open admin screens', async ({ page }) => {
  await page.goto('/login');
  await signIn(page, 'operator.e2e@example.com', PASSWORD);
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();
  await expect(page.getByRole('link', { name: 'Users' })).toHaveCount(0);

  await page.goto('/users');
  await expect(page.getByText('403')).toBeVisible();
});
