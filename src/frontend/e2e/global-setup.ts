import { execFileSync } from 'node:child_process';

/**
 * Seeds the fixture accounts through the backend's own service layer, replacing whatever a
 * previous run left behind so lockout counters and account states are deterministic.
 */
const VENV_PYTHON = process.platform === 'win32' ? '.venv\\Scripts\\python.exe' : '.venv/bin/python';

export default function globalSetup(): void {
  execFileSync(VENV_PYTHON, ['-m', 'tests.e2e_seed'], {
    cwd: process.cwd(),
    env: { ...process.env, PYTHONPATH: 'src/backend', SIA_DATA_DIR: 'var/e2e' },
    stdio: 'inherit',
  });
}
