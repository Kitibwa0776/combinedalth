import { useEffect, useState } from "react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { useAuth } from "../context/AuthContext";
import { workspaceService } from "../services/workspaceService";

export default function SettingsPage() {
  const { currentUser } = useAuth();
  const [form, setForm] = useState({
    notification_email: currentUser?.email || "",
    default_review_mode: "standard",
    enable_compliance_reminders: true,
    show_analytics_on_dashboard: true,
    require_manager_approval_before_export: false
  });
  const [message, setMessage] = useState("");

  useEffect(() => {
    workspaceService.getSettings().then(setForm).catch(() => undefined);
  }, []);

  const handleChange = (event) => {
    const { name, value, type, checked } = event.target;
    setForm((current) => ({ ...current, [name]: type === "checkbox" ? checked : value }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    await workspaceService.updateSettings(form);
    setMessage("Settings saved successfully.");
  };

  return (
    <AppLayout>
      <PageHeader title="Settings" subtitle="Application preferences backed by the API." />

      <form className="form-grid" onSubmit={handleSubmit}>
        <article className="panel">
          <label>
            Notification email
            <input name="notification_email" value={form.notification_email || ""} onChange={handleChange} />
          </label>

          <label>
            Default review mode
            <select name="default_review_mode" value={form.default_review_mode || "standard"} onChange={handleChange}>
              <option value="standard">Standard review</option>
              <option value="fast">Fast review</option>
              <option value="deep">Deep review</option>
            </select>
          </label>

          <label className="checkbox-row">
            <input name="enable_compliance_reminders" type="checkbox" checked={Boolean(form.enable_compliance_reminders)} onChange={handleChange} />
            <span>Enable compliance reminders</span>
          </label>
        </article>

        <article className="panel">
          <label className="checkbox-row">
            <input name="show_analytics_on_dashboard" type="checkbox" checked={Boolean(form.show_analytics_on_dashboard)} onChange={handleChange} />
            <span>Show analytics on dashboard</span>
          </label>

          <label className="checkbox-row">
            <input name="require_manager_approval_before_export" type="checkbox" checked={Boolean(form.require_manager_approval_before_export)} onChange={handleChange} />
            <span>Require manager approval before export</span>
          </label>

          {message ? <div className="form-message success">{message}</div> : null}
          <button className="primary-button" type="submit">Save settings</button>
        </article>
      </form>
    </AppLayout>
  );
}
