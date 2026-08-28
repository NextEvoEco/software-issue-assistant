import type { ReactNode } from 'react';

export type TagTone = 'neutral' | 'primary' | 'success' | 'warning' | 'danger';

export interface TagProps {
  tone?: TagTone;
  children: ReactNode;
}

export function Tag({ tone = 'neutral', children }: TagProps) {
  return <span className={tone === 'neutral' ? 'tag' : `tag tag--${tone}`}>{children}</span>;
}
