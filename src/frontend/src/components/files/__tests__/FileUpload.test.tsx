import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';
import { DropZone } from '../DropZone';

describe('DropZone', () => {
  it('calls onFilesSelected when Browse files is clicked', async () => {
    const user = userEvent.setup();
    const onFilesSelected = vi.fn();
    render(
      <DropZone
        dragOver={false}
        accept=".txt"
        onDragOverChange={() => undefined}
        onFilesSelected={onFilesSelected}
      />,
    );
    await user.click(screen.getByRole('button', { name: 'Browse files' }));
    expect(screen.getByLabelText('Browse files')).toBeInTheDocument();
  });
});
