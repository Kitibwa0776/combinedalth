import { useEffect, useState } from "react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { workspaceService } from "../services/workspaceService";

export default function TeamPage() {
  const [team, setTeam] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    workspaceService
      .getTeam()
      .then(setTeam)
      .catch((err) => setError(err.message || "Failed to load team."));
  }, []);

  return (
    <AppLayout>
      <PageHeader title="Team" subtitle="People involved in project review, compliance, and oversight." />
      {error ? <div className="form-message error">{error}</div> : null}

      <section className="card-grid three">
        {team.map((member) => (
          <article key={member.id} className="panel">
            <div className="avatar-lg">{member.name.charAt(0)}</div>
            <h3>{member.name}</h3>
            <p>{member.role.replaceAll("_", " ")}</p>
            <div className="details-list compact">
              <div><span>Department</span><strong>{member.department}</strong></div>
              <div><span>Status</span><strong>{member.status}</strong></div>
              <div><span>Company</span><strong>{member.company || "Aletheia"}</strong></div>
            </div>
          </article>
        ))}
      </section>
    </AppLayout>
  );
}
