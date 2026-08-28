import { NavLink } from 'react-router-dom';

import { DEFAULT_DESTINATIONS, type NavigationDestination } from './navigationDestinations';

/** Navigation rail (docs/design/ui-components.md, Navigation Rail). */

export interface NavigationRailProps {
  destinations?: readonly NavigationDestination[];
  isAdmin?: boolean;
}

export function NavigationRail({
  destinations = DEFAULT_DESTINATIONS,
  isAdmin = false,
}: NavigationRailProps) {
  // Hiding an admin entry is a convenience only; the backend refuses the operation
  // regardless of whether its link was rendered (NFR-SEC-001).
  const visible = destinations.filter((destination) => !destination.adminOnly || isAdmin);

  return (
    <nav className="nav-rail" aria-label="Primary">
      {visible.map((destination) => (
        <NavLink
          key={destination.to}
          to={destination.to}
          end
          className="nav-rail__item"
          aria-label={destination.label}
          title={destination.label}
        >
          <span aria-hidden="true">{destination.glyph}</span>
        </NavLink>
      ))}
    </nav>
  );
}
