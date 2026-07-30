import { NavLink, Outlet } from 'react-router-dom';
import styles from './AppShell.module.css';

export function AppShell() {
  return (
    <div className={styles.shell}>
      <aside className={styles.sidebar} aria-label="Main navigation">
        <nav className={styles.nav}>
          <NavLink
            to="/"
            end
            className={({ isActive }) => (isActive ? styles.active : '')}
            aria-label="Issue Trace Search"
          >
            C
          </NavLink>
          <NavLink to="/files" className={({ isActive }) => (isActive ? styles.active : '')} aria-label="Files">
            F
          </NavLink>
          <NavLink
            to="/files/upload"
            className={({ isActive }) => (isActive ? styles.active : '')}
            aria-label="Upload files"
          >
            U
          </NavLink>
        </nav>
      </aside>
      <div className={styles.main}>
        <Outlet />
      </div>
    </div>
  );
}
