import { useMemo, useState } from "react";

import type { AuthUser } from "../../auth/AuthScreens";

type Role = "admin" | "user";
type Status = "active" | "inactive";

interface Account {
  id: string;
  email: string;
  role: Role;
  status: Status;
  lastLogin: string | null;
}

const seedAccounts: Account[] = [
  { id: "admin-1", email: "wei.chen@example.com", role: "admin", status: "active", lastLogin: "2026-09-01 09:12" },
  { id: "user-1", email: "alice@example.com", role: "user", status: "active", lastLogin: "2026-08-31 16:40" },
  { id: "user-2", email: "bob@example.com", role: "user", status: "inactive", lastLogin: null },
];

export function UserManagementScreen({ user }: { user: AuthUser | null }) {
  const [accounts, setAccounts] = useState<Account[]>(seedAccounts);
  const [query, setQuery] = useState("");
  const [roleFilter, setRoleFilter] = useState<"all" | Role>("all");
  const [statusFilter, setStatusFilter] = useState<"all" | Status>("all");
  const [newEmail, setNewEmail] = useState("");
  const [newRole, setNewRole] = useState<Role>("user");
  const [notice, setNotice] = useState<string | null>(null);

  const stats = useMemo(
    () => ({
      total: accounts.length,
      active: accounts.filter((account) => account.status === "active").length,
      inactive: accounts.filter((account) => account.status === "inactive").length,
    }),
    [accounts],
  );

  const visible = accounts.filter((account) => {
    if (query && !account.email.toLowerCase().includes(query.toLowerCase())) {
      return false;
    }
    if (roleFilter !== "all" && account.role !== roleFilter) {
      return false;
    }
    if (statusFilter !== "all" && account.status !== statusFilter) {
      return false;
    }
    return true;
  });

  function createAccount() {
    const email = newEmail.trim().toLowerCase();
    if (!email) {
      setNotice("Email is required to create an account.");
      return;
    }
    if (accounts.some((account) => account.email === email)) {
      setNotice("An account with this email already exists.");
      return;
    }
    setAccounts((current) => [
      ...current,
      { id: `user-${current.length + 1}`, email, role: newRole, status: "active", lastLogin: null },
    ]);
    setNewEmail("");
    setNotice(`Account ${email} created. A welcome email was sent.`);
  }

  function toggleStatus(id: string) {
    setAccounts((current) =>
      current.map((account) =>
        account.id === id
          ? { ...account, status: account.status === "active" ? "inactive" : "active" }
          : account,
      ),
    );
  }

  return (
    <section className="admin-screen" aria-labelledby="users-title">
      <div className="settings-topline">
        <div>
          Admin <span>/</span> <strong>User Management</strong>
        </div>
        <div className="settings-user">
          <span className="admin-pill">Admin only</span>
          <span>{user?.email}</span>
        </div>
      </div>
      <header className="settings-hero">
        <div>
          <h2 id="users-title">User Management</h2>
          <p>Create accounts, assign a single role, and manage account status.</p>
        </div>
      </header>

      <div className="stat-row" role="group" aria-label="Account statistics">
        <div className="stat-card">
          <span className="stat-label">Total users</span>
          <strong className="stat-value">{stats.total}</strong>
        </div>
        <div className="stat-card">
          <span className="stat-label">Active</span>
          <strong className="stat-value">{stats.active}</strong>
        </div>
        <div className="stat-card">
          <span className="stat-label">Inactive</span>
          <strong className="stat-value">{stats.inactive}</strong>
        </div>
      </div>

      <section className="panel settings-card">
        <h3>Create account</h3>
        <div className="settings-grid">
          <label>
            Email
            <input value={newEmail} onChange={(event) => setNewEmail(event.target.value)} />
          </label>
          <label>
            Role
            <select value={newRole} onChange={(event) => setNewRole(event.target.value as Role)}>
              <option value="user">User</option>
              <option value="admin">Admin</option>
            </select>
          </label>
          <div className="auth-actions end">
            <button className="primary-button" type="button" onClick={createAccount}>
              Create account
            </button>
          </div>
        </div>
        {notice ? <div className="callout success">{notice}</div> : null}
      </section>

      <section className="panel settings-card">
        <div className="filter-row">
          <label>
            Search
            <input value={query} onChange={(event) => setQuery(event.target.value)} />
          </label>
          <label>
            Role
            <select value={roleFilter} onChange={(event) => setRoleFilter(event.target.value as "all" | Role)}>
              <option value="all">All roles</option>
              <option value="admin">Admin</option>
              <option value="user">User</option>
            </select>
          </label>
          <label>
            Status
            <select
              value={statusFilter}
              onChange={(event) => setStatusFilter(event.target.value as "all" | Status)}
            >
              <option value="all">All statuses</option>
              <option value="active">Active</option>
              <option value="inactive">Inactive</option>
            </select>
          </label>
        </div>

        <div className="table-wrap">
        <table className="data-table">
          <thead>
            <tr>
              <th>Email</th>
              <th>Role</th>
              <th>Status</th>
              <th>Last login</th>
              <th>Operations</th>
            </tr>
          </thead>
          <tbody>
            {visible.map((account) => (
              <tr key={account.id}>
                <td>{account.email}</td>
                <td>{account.role}</td>
                <td>
                  <span className={account.status === "active" ? "tag tag-green" : "tag tag-red"}>
                    {account.status}
                  </span>
                </td>
                <td>{account.lastLogin ?? "—"}</td>
                <td>
                  <button type="button" onClick={() => toggleStatus(account.id)}>
                    {account.status === "active" ? "Deactivate" : "Activate"}
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        </div>
      </section>
    </section>
  );
}
