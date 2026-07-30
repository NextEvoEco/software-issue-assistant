import { render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { FileListRow } from '../FileListRow';

describe('FileListRow', () => {
  it('shows Not analyzed badge before ready stage', () => {
    render(
      <FileListRow
        file={{
          id: '1',
          name: 'notes.txt',
          mime: 'text/plain',
          size: 100,
          uploadedAt: '2026-07-30T00:00:00.000Z',
          type: 'TXT',
          stage: 'parsing',
          parsedFields: [],
        }}
        expanded={false}
        onToggleExpand={vi.fn()}
      />,
    );
    expect(screen.getByText('Not analyzed')).toBeInTheDocument();
  });
});
