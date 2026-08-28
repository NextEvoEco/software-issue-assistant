import { fileURLToPath, URL } from 'node:url';

import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

const frontendRoot = fileURLToPath(new URL('./src/frontend', import.meta.url));

// The app root is src/frontend rather than the conventional <app-root>/src because
// docs/specs/css.md v0.1.2 confines all source code to a single top-level src/.
export default defineConfig({
  root: frontendRoot,
  plugins: [react()],
  resolve: {
    alias: {
      '@app': fileURLToPath(new URL('./src/frontend/app', import.meta.url)),
      '@shared': fileURLToPath(new URL('./src/frontend/shared', import.meta.url)),
      '@features': fileURLToPath(new URL('./src/frontend/features', import.meta.url)),
    },
  },
  build: {
    outDir: fileURLToPath(new URL('./dist', import.meta.url)),
    emptyOutDir: true,
  },
  server: {
    proxy: {
      '/api': process.env.SIA_API_TARGET ?? 'http://127.0.0.1:8000',
    },
  },
  test: {
    // Paths are relative to `root` (src/frontend), not to the repository root.
    environment: 'jsdom',
    globals: true,
    setupFiles: ['./test-setup.ts'],
    include: ['**/*.test.{ts,tsx}'],
    css: true,
  },
});
