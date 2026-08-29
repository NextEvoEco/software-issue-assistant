import { expect, test } from '@playwright/test';

/**
 * STS-TC-E2E-001 - login, protected navigation, and logout as one workflow against the
 * real backend (docs/specs/sts.md; docs/design/login.html, logout_confirmation.html,
 * account_locked.html).
 */

const ADMIN = 'wei.chen@example.com';
const INACTIVE = 'dormant.wu@example.com';
const LOCKABLE = 'viewer.lee@example.com';
const PASSWORD = 'e2e-correct-horse-battery';

async function signIn(page: import('@playwright/test').Page, email: string, password: string) {
  await page.getByLabel('Email').fill(email);
  await page.getByLabel('Password').fill(password);
  await page.getByRole('button', { name: 'Sign in' }).click();
}

test('an unauthenticated visitor is sent to the login screen', async ({ page }) => {
  await page.goto('/');

  await expect(page).toHaveURL(/\/login$/);
  await expect(page.getByRole('heading', { name: 'Sign In' })).toBeVisible();
});

test('login, protected navigation, reload, and logout', async ({ page }) => {
  await page.goto('/login');
  await signIn(page, ADMIN, PASSWORD);

  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();
  await expect(page).toHaveURL(/\/$/);

  // The session must survive a reload, which is what makes it a session rather than
  // in-memory state.
  await page.reload();
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();

  await page.getByRole('link', { name: 'Logout' }).click();
  const dialog = page.getByRole('dialog');
  await expect(dialog).toBeVisible();

  await page.getByRole('button', { name: 'Cancel' }).click();
  await expect(dialog).toBeHidden();
  await expect(page.getByRole('heading', { name: 'Problem Trace Search' })).toBeVisible();

  await page.getByRole('link', { name: 'Logout' }).click();
  await page.getByRole('button', { name: 'Log out' }).click();

  await expect(page).toHaveURL(/\/login$/);

  // Going back must not restore the ended session.
  await page.goto('/');
  await expect(page).toHaveURL(/\/login$/);
});

test('wrong credentials keep the visitor on the form with a stated reason', async ({ page }) => {
  await page.goto('/login');
  await signIn(page, ADMIN, 'not-the-password');

  await expect(page.getByRole('alert')).toContainText('Incorrect email or password.');
  await expect(page.getByRole('heading', { name: 'Sign In' })).toBeVisible();
});

test('an inactive account cannot sign in', async ({ page }) => {
  await page.goto('/login');
  await signIn(page, INACTIVE, PASSWORD);

  await expect(page.getByRole('alert')).toContainText('not active');
  await expect(page.getByRole('heading', { name: 'Sign In' })).toBeVisible();
});

// Runs last on purpose: it leaves its account locked.
test('repeated failures lock the account and show the lock detail', async ({ page }) => {
  for (let attempt = 0; attempt < 4; attempt += 1) {
    await page.goto('/login');
    await signIn(page, LOCKABLE, 'wrong-password');
    await expect(page.getByRole('alert')).toContainText('Incorrect email or password.');
  }

  await page.goto('/login');
  await signIn(page, LOCKABLE, 'wrong-password');

  await expect(page.getByRole('heading', { name: 'Account Locked' })).toBeVisible();
  await expect(page.getByText(LOCKABLE)).toBeVisible();
  await expect(page.getByText('5', { exact: true })).toBeVisible();
  await expect(page.getByRole('link', { name: 'Back to sign in' })).toBeVisible();
  await expect(page.getByRole('link', { name: 'Contact admin' })).toBeVisible();

  // A locked account must stay locked even with the right password.
  await page.goto('/login');
  await signIn(page, LOCKABLE, PASSWORD);
  await expect(page.getByRole('heading', { name: 'Account Locked' })).toBeVisible();
});
