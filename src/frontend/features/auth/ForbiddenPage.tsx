import { useNavigate } from 'react-router-dom';

import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Tag } from '@shared/ui/Tag';

export interface ForbiddenPageProps {
  requiredRole?: string;
}

/**
 * Follows docs/design/forbidden.html: the 403 code, required role, current role, a
 * return action, and a contact-administrator action (FR-AUTH-004).
 */
export function ForbiddenPage({ requiredRole = 'Admin' }: ForbiddenPageProps) {
  const navigate = useNavigate();
  const { user } = useSession();
  const currentRole = user ? `${user.role[0]?.toUpperCase()}${user.role.slice(1)}` : 'None';

  return (
    <section className="state-card">
      <div className="state-card__code">403</div>
      <h1>You do not have access to this page</h1>
      <p className="muted">
        This section is restricted to administrators. Contact an administrator if your role should
        include this permission.
      </p>

      <div className="role-line">
        <Tag tone="primary">Required: {requiredRole}</Tag>
        <Tag>Current: {currentRole}</Tag>
      </div>

      <div className="dialog__actions">
        <Button onClick={() => navigate(-1)}>Go back</Button>
        <a className="btn btn--primary" href="mailto:admin@example.com">
          Contact admin
        </a>
      </div>
    </section>
  );
}
