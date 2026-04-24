import { useEffect, useState } from "react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { workspaceService } from "../services/workspaceService";

export default function NotificationsPage() {
  const [items, setItems] = useState([]);
  const [error, setError] = useState("");

  const load = async () => {
    try {
      const data = await workspaceService.getNotifications();
      setItems(data);
    } catch (err) {
      setError(err.message || "Failed to load notifications.");
    }
  };

  useEffect(() => {
    load();
  }, []);

  const handleMarkRead = async (id) => {
    await workspaceService.markNotificationRead(id);
    load();
  };

  return (
    <AppLayout>
      <PageHeader title="Notifications" subtitle="Alerts, activity updates, and review reminders." />
      {error ? <div className="form-message error">{error}</div> : null}

      <section className="stack-list">
        {items.map((item) => (
          <article key={item.id} className="panel notification-item">
            <div>
              <strong>{item.title}</strong>
              <p>{item.message}</p>
            </div>
            <div className="right-inline">
              <small>{item.time}</small>
              {!item.is_read ? (
                <button type="button" className="ghost-button small" onClick={() => handleMarkRead(item.id)}>
                  Mark read
                </button>
              ) : null}
            </div>
          </article>
        ))}
      </section>
    </AppLayout>
  );
}
