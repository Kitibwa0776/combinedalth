import { useEffect, useState } from "react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { useAuth } from "../context/AuthContext";

export default function AdminPage() {
  const { users, loadUsers } = useAuth();

  useEffect(() => {
    loadUsers();
  }, []);

  return (
    <AppLayout>
      <PageHeader title="Admin" subtitle="Manage users, platform readiness, and role access." />

      <section className="split-grid">
        <article className="panel">
          <h3>User accounts</h3>
          <div className="stack-list">
            {users.map((user) => (
              <div key={user.id} className="list-card">
                <div>
                  <strong>{user.name || user.full_name}</strong>
                  <p>{user.email}</p>
                </div>
                <span className="info-chip">{user.role.replaceAll("_", " ")}</span>
              </div>
            ))}
          </div>
        </article>

        <article className="panel">
          <h3>Integration status</h3>
          <ul className="bullet-list">
            <li>Authentication connected to JWT backend</li>
            <li>Projects loaded from API</li>
            <li>Reports upload through backend endpoint</li>
            <li>Notification settings backed by API</li>
          </ul>
        </article>
      </section>
    </AppLayout>
  );
}
