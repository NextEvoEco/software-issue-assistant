import type { ReactNode } from 'react';

import { Tag } from '@shared/ui/Tag';
import { useSession } from '@shared/session/sessionContext';

export function AdminPageFrame({
  crumb,
  title,
  subtitle,
  actions,
  children,
}: {
  crumb: string;
  title: string;
  subtitle: string;
  actions?: ReactNode;
  children: ReactNode;
}) {
  const { user } = useSession();
  return (
    <section className="workspace">
      <div className="workspace__topline">
        <div>
          Admin <span className="muted">/</span> <strong>{crumb}</strong>
        </div>
        <div className="workspace__top-actions">
          <Tag tone="primary">Admin only</Tag>
          <span>{user?.email}</span>
        </div>
      </div>
      <header className="workspace__hero">
        <div>
          <h1>{title}</h1>
          <p className="subtitle">{subtitle}</p>
        </div>
        {actions}
      </header>
      <div className="workspace__content">{children}</div>
    </section>
  );
}
