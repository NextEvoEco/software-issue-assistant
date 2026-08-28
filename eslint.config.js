import js from '@eslint/js';
import prettier from 'eslint-config-prettier';
import reactHooks from 'eslint-plugin-react-hooks';
import reactRefresh from 'eslint-plugin-react-refresh';
import tseslint from 'typescript-eslint';

export default tseslint.config(
  // `docs/design` holds prototype assets owned by the design contract, not application
  // source; linting them would report on files no task is allowed to change.
  { ignores: ['dist', 'node_modules', '.venv', 'var', 'coverage', 'docs'] },
  js.configs.recommended,
  ...tseslint.configs.recommended,
  {
    files: ['src/frontend/**/*.{ts,tsx}'],
    plugins: {
      'react-hooks': reactHooks,
      'react-refresh': reactRefresh,
    },
    rules: {
      ...reactHooks.configs.recommended.rules,
      'react-refresh/only-export-components': ['warn', { allowConstantExport: true }],
    },
  },
  {
    // docs/engineering/conventions.md: feature modules reach the backend only through
    // the API client contract, never through an infrastructure client.
    files: ['src/frontend/features/**/*.{ts,tsx}'],
    rules: {
      'no-restricted-imports': [
        'error',
        {
          patterns: [
            {
              group: ['@app/*'],
              message: 'Feature modules must not import the application shell.',
            },
          ],
        },
      ],
    },
  },
  {
    // A test may compose a feature with the shell it runs inside; the import rule above
    // is about production dependency direction.
    files: ['**/*.test.{ts,tsx}', 'src/frontend/test-support/**/*.ts'],
    rules: { 'no-restricted-imports': 'off' },
  },
  prettier,
);
