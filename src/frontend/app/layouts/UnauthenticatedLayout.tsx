import { Outlet } from 'react-router-dom';

/** Shell for signed-out screens (login, account locked, forbidden). Intentionally empty. */
export function UnauthenticatedLayout() {
  return (
    <div className="centered-shell">
      <main className="centered-shell__panel" id="main-content">
        <Outlet />
      </main>
    </div>
  );
}
