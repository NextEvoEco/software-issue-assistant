import { useEffect, useRef } from 'react';
import { subscribeFileStatus } from '../api/filesApi';
import type { FileStatusEvent } from '../types/files';

export function useFileStatusSSE(
  fileId: string | undefined,
  enabled: boolean,
  onEvent: (event: FileStatusEvent) => void,
): void {
  const onEventRef = useRef(onEvent);
  onEventRef.current = onEvent;

  useEffect(() => {
    if (!enabled || !fileId) return undefined;
    return subscribeFileStatus(fileId, (event) => onEventRef.current(event));
  }, [enabled, fileId]);
}
