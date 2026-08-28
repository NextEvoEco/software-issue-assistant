import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { useSession } from '@shared/session/sessionContext';
import { Button } from '@shared/ui/Button';
import { Callout } from '@shared/ui/Callout';
import { Dialog } from '@shared/ui/Dialog';

/**
 * Follows docs/design/logout_confirmation.html. Cancelling keeps the current session
 * intact; confirming ends it and returns to `/login` (FR-AUTH-002).
 */
export function LogoutConfirmationPage() {
  const navigate = useNavigate();
  const { user, signOut } = useSession();
  const [ending, setEnding] = useState(false);

  async function confirm() {
    setEnding(true);
    await signOut();
    navigate('/login', { replace: true });
  }

  return (
    <>
      <h1>Logout Confirmation</h1>
      <p className="subtitle">Confirm before ending the current session.</p>

      <Dialog
        title="Log out of this workspace?"
        description={`The active session for ${user?.email ?? 'this account'} will end immediately.`}
        onDismiss={() => navigate(-1)}
        actions={
          <>
            <Button onClick={() => navigate(-1)} disabled={ending}>
              Cancel
            </Button>
            <Button variant="primary" onClick={confirm} loading={ending}>
              Log out
            </Button>
          </>
        }
      >
        <Callout>
          Any unsaved form changes or in-progress uploads may be lost. You will need to sign in
          again to continue.
        </Callout>
      </Dialog>
    </>
  );
}
