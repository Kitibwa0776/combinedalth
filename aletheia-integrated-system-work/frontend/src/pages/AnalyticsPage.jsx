import { useEffect, useState } from "react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { workspaceService } from "../services/workspaceService";

export default function AnalyticsPage() {
  const [items, setItems] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    workspaceService
      .getAnalytics()
      .then(setItems)
      .catch((err) => setError(err.message || "Failed to load analytics."));
  }, []);

  const total = items.reduce((sum, item) => sum + item.value, 0);

  return (
    <AppLayout>
      <PageHeader title="Analytics" subtitle="Visual summary of project status distribution." />

      {error ? <div className="form-message error">{error}</div> : null}

      <section className="panel">
        <h3>Status distribution</h3>
        <div className="analytics-stack">
          {items.map((item) => {
            const percent = total ? Math.round((item.value / total) * 100) : 0;
            return (
              <div key={item.label} className="analytics-row">
                <div className="analytics-top">
                  <strong>{item.label}</strong>
                  <span>{item.value}% bucket · {percent}% of mix</span>
                </div>
                <div className="progress-track large">
                  <div className="progress-fill" style={{ width: `${item.value}%` }} />
                </div>
              </div>
            );
          })}
        </div>
      </section>

      <section className="split-grid">
        <article className="panel">
          <h3>Interpretation</h3>
          <p>The percentages now come from backend project data rather than fixed mock values.</p>
        </article>
        <article className="panel">
          <h3>Export readiness</h3>
          <p>This page is ready for richer charts later without changing the route or layout.</p>
        </article>
      </section>
    </AppLayout>
  );
}
