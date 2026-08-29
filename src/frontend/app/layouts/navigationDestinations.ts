/**
 * Navigation destinations. Feature destinations are registered by T03-T07; T02 adds the
 * logout entry point (docs/design/ui-components.md, Navigation Rail).
 */

export interface NavigationDestination {
  to: string;
  label: string;
  glyph: string;
  adminOnly?: boolean;
}

export const DEFAULT_DESTINATIONS: readonly NavigationDestination[] = [
  { to: '/', label: 'Search', glyph: '⌕' },
  { to: '/history', label: 'Chat History', glyph: '▣' },
  { to: '/files', label: 'Files', glyph: '▤' },
  { to: '/upload', label: 'Upload', glyph: '↑' },
  { to: '/users', label: 'Users', glyph: '☺', adminOnly: true },
  { to: '/audit', label: 'Audit Log', glyph: '☰', adminOnly: true },
  { to: '/feedback', label: 'Feedback History', glyph: '★' },
  { to: '/smtp', label: 'SMTP', glyph: '✉', adminOnly: true },
  { to: '/settings', label: 'Settings', glyph: '⚙' },
  { to: '/logout', label: 'Logout', glyph: '⇥' },
];
