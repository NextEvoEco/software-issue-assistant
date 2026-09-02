import type { AuthUser } from "./AuthScreens";

type GuardedRoute = {
  route: string;
  public?: boolean;
  requiredRole?: AuthUser["role"];
};

export type RouteAccess =
  | { state: "allowed" }
  | { state: "login_required" }
  | { state: "forbidden"; requiredRole: AuthUser["role"]; currentRole: AuthUser["role"] };

export function resolveRouteAccess(route: GuardedRoute, user: AuthUser | null): RouteAccess {
  if (route.public) {
    return { state: "allowed" };
  }
  if (!user) {
    return { state: "login_required" };
  }
  if (route.requiredRole && user.role !== route.requiredRole) {
    return { state: "forbidden", requiredRole: route.requiredRole, currentRole: user.role };
  }
  return { state: "allowed" };
}

export function ForbiddenScreen({
  requiredRole,
  currentRole,
  currentEmail,
  onBack,
}: {
  requiredRole: AuthUser["role"];
  currentRole: AuthUser["role"];
  currentEmail: string;
  onBack: () => void;
}) {
  return (
    <section className="forbidden-workspace" aria-labelledby="forbidden-title">
      <div className="forbidden-topline">
        <div>
          Auth <span>/</span> <strong>Forbidden</strong>
        </div>
        <div className="forbidden-user">
          <span className="admin-pill">Access denied</span>
          <span>{currentEmail}</span>
        </div>
      </div>
      <header className="forbidden-hero">
        <div>
          <h2 id="forbidden-title">Forbidden</h2>
          <p>The current role cannot access this area.</p>
        </div>
      </header>
      <div className="forbidden-content">
        <section className="forbidden-card">
          <div className="forbidden-code">403</div>
          <h3>You do not have access to this page</h3>
          <p>
            This section is restricted to administrators. Contact an administrator if your role
            should include this permission.
          </p>
          <div className="role-line">
            <span className="tag tag-blue">Required: {formatRole(requiredRole)}</span>
            <span className="tag">Current: {formatRole(currentRole)}</span>
          </div>
          <div className="auth-actions center">
            <button type="button" onClick={onBack}>
              Go back
            </button>
            <a className="primary-link" href="mailto:admin@example.com">
              Contact admin
            </a>
          </div>
        </section>
      </div>
    </section>
  );
}

function formatRole(role: AuthUser["role"]) {
  return role === "admin" ? "Admin" : "User";
}
