import { Outlet } from 'react-router-dom';

import { PreferenceHydrator } from '@features/settings/PreferenceHydrator';
import { useIsAdmin } from '@shared/session/sessionContext';

import { NavigationRail } from './NavigationRail';

/** Shell for signed-in screens: navigation rail plus a work area. */
export function AuthenticatedLayout() {
  return (
    <div className="app-shell">
      <PreferenceHydrator />
      <NavigationRail isAdmin={useIsAdmin()} />
      <main className="app-shell__main" id="main-content">
        <Outlet />
      </main>
    </div>
  );
}
