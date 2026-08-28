import { defineConfig, devices } from '@playwright/test';

/**
 * First end-to-end configuration (STS-TC-E2E-001). Both servers are started by Playwright
 * against a throwaway data directory so an E2E run never touches a developer's `var/`.
 */

const E2E_DATA_DIR = 'var/e2e';
const BACKEND_PORT = 8131;
const FRONTEND_PORT = 5183;

// The virtualenv interpreter path differs per platform, and on Windows the command is
// handed to cmd.exe, which does not accept forward slashes here.
const VENV_PYTHON = process.platform === 'win32' ? '.venv\\Scripts\\python.exe' : '.venv/bin/python';

const backendEnv = {
  SIA_DATA_DIR: E2E_DATA_DIR,
  SIA_SESSION_SECRET: 'e2e-session-secret-that-is-long-enough-for-hs256',
};

export default defineConfig({
  testDir: 'src/frontend/e2e',
  fullyParallel: false,
  workers: 1,
  retries: 0,
  reporter: [['list']],
  globalSetup: './src/frontend/e2e/global-setup.ts',
  use: {
    baseURL: `http://127.0.0.1:${FRONTEND_PORT}`,
    trace: 'retain-on-failure',
  },
  projects: [{ name: 'chromium', use: { ...devices['Desktop Chrome'] } }],
  webServer: [
    {
      command: `${VENV_PYTHON} -m uvicorn app.main:app --app-dir src/backend --host 127.0.0.1 --port ${BACKEND_PORT}`,
      url: `http://127.0.0.1:${BACKEND_PORT}/api/health`,
      env: backendEnv,
      reuseExistingServer: false,
      timeout: 60_000,
    },
    {
      // --host is explicit: Vite otherwise binds `localhost`, which on Windows can resolve
      // to ::1 only, and Playwright polls the IPv4 address.
      command: `npm run dev -- --host 127.0.0.1 --port ${FRONTEND_PORT} --strictPort`,
      url: `http://127.0.0.1:${FRONTEND_PORT}`,
      env: { SIA_API_TARGET: `http://127.0.0.1:${BACKEND_PORT}` },
      reuseExistingServer: false,
      timeout: 60_000,
    },
  ],
});
