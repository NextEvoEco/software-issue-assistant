const events = [
  {
    timestamp: "2026-09-02 12:42",
    user: "wei.chen@example.com",
    action: "Login",
    details: "Session issued",
    ip: "127.0.0.1",
    result: "Success",
  },
  {
    timestamp: "2026-09-02 12:39",
    user: "viewer.lee@example.com",
    action: "Admin area",
    details: "Audit log access denied",
    ip: "127.0.0.1",
    result: "Denied",
  },
  {
    timestamp: "2026-09-02 12:35",
    user: "admin@example.com",
    action: "Role change",
    details: "Changed user role to user",
    ip: "127.0.0.1",
    result: "Success",
  },
];

export function AuditLogScreen() {
  return (
    <section className="audit-screen" aria-labelledby="audit-title">
      <div className="screen-heading">
        <div>
          <h2 id="audit-title">Audit Log</h2>
          <p>Security events, administrative activity, and access results.</p>
        </div>
        <span className="status-pill">Admin only</span>
      </div>

      <section className="audit-stats" aria-label="Audit summary">
        <div>
          <strong>3</strong>
          <span>Events</span>
        </div>
        <div>
          <strong>1</strong>
          <span>Denied</span>
        </div>
        <div>
          <strong>90 days</strong>
          <span>Retention</span>
        </div>
      </section>

      <section className="audit-filters" aria-label="Audit filters">
        <label>
          Search
          <input placeholder="User, action, or IP" />
        </label>
        <label>
          Result
          <select defaultValue="all">
            <option value="all">All results</option>
            <option value="success">Success</option>
            <option value="denied">Denied</option>
            <option value="failure">Failure</option>
          </select>
        </label>
      </section>

      <div className="table-wrap">
        <table className="audit-table">
          <thead>
            <tr>
              <th>Timestamp</th>
              <th>User</th>
              <th>Action Type</th>
              <th>Details</th>
              <th>IP Address</th>
              <th>Result</th>
            </tr>
          </thead>
          <tbody>
            {events.map((event) => (
              <tr key={`${event.timestamp}-${event.user}-${event.action}`}>
                <td>{event.timestamp}</td>
                <td>{event.user}</td>
                <td>{event.action}</td>
                <td>{event.details}</td>
                <td>{event.ip}</td>
                <td>
                  <span className={event.result === "Denied" ? "result denied" : "result"}>
                    {event.result}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
