import type { ReactNode } from 'react';

export type CalloutTone = 'info' | 'success' | 'warning' | 'error';

export interface CalloutProps {
  tone?: CalloutTone;
  children: ReactNode;
}

export function Callout({ tone = 'info', children }: CalloutProps) {
  return (
    // docs/design/ui-components.md: error tone announces assertively, everything else
    // politely. Colour alone never carries the state, so the text says it too.
    <div className={`callout callout--${tone}`} role={tone === 'error' ? 'alert' : 'status'}>
      {children}
    </div>
  );
}
