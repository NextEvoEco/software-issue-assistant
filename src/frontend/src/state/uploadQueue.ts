import type { FileStage, QueueItem } from '../types/files';

export type UploadQueueAction =
  | { type: 'add'; items: QueueItem[] }
  | { type: 'patch'; localId: string; patch: Partial<QueueItem> }
  | { type: 'remove'; localId: string }
  | { type: 'reset' };

export function uploadQueueReducer(state: QueueItem[], action: UploadQueueAction): QueueItem[] {
  switch (action.type) {
    case 'add':
      return [...state, ...action.items];
    case 'patch':
      return state.map((item) =>
        item.localId === action.localId ? { ...item, ...action.patch } : item,
      );
    case 'remove':
      return state.filter((item) => item.localId !== action.localId);
    case 'reset':
      return [];
    default:
      return state;
  }
}

export function isTerminalStage(stage: FileStage): boolean {
  return stage === 'ready' || stage === 'error';
}
