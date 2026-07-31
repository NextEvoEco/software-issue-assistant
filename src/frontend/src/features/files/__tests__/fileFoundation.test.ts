import { describe, expect, it } from 'vitest';
import { validateSelectedFiles } from '../../../lib/fileValidation';
import { isTerminalStage, uploadQueueReducer } from '../../../state/uploadQueue';

describe('fileValidation', () => {
  it('rejects unsupported formats', () => {
    const file = new File(['x'], 'image.png', { type: 'image/png' });
    const issues = validateSelectedFiles([file]);
    expect(issues[0]?.message).toContain('Unsupported');
  });

  it('rejects batches over five files', () => {
    const files = Array.from({ length: 6 }, (_, index) => new File(['a'], `f${index}.txt`));
    const issues = validateSelectedFiles(files);
    expect(issues[0]?.message).toContain('Maximum 5');
  });
});

describe('uploadQueueReducer', () => {
  it('patches queue item stage from server payload', () => {
    const next = uploadQueueReducer(
      [
        {
          localId: 'local-1',
          name: 'a.txt',
          size: 1,
          type: 'TXT',
          stage: 'upload',
          progress: 0,
          parsedFields: [],
        },
      ],
      {
        type: 'patch',
        localId: 'local-1',
        patch: { stage: 'ready', parsedFields: ['problem_description'] },
      },
    );
    expect(next[0]?.stage).toBe('ready');
    expect(isTerminalStage(next[0]!.stage)).toBe(true);
  });
});
