import { useEffect, useState } from "react";
import { CheckCircle2, CircleAlert, Shield } from "lucide-react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { complianceService } from "../services/complianceService";
import { reportService } from "../services/reportService";

export default function CompliancePage() {
  const [checks, setChecks] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    complianceService
      .getAll()
      .then((results) => {
        const mapped = results.slice(0, 4).map((item) => ({
          name: item.reportTitle || item.projectName,
          result: item.complianceLevel,
          tone:
            item.complianceLevel === "Compliant"
              ? "success"
              : item.complianceLevel === "Critical"
              ? "danger"
              : "warning"
        }));
        setChecks(mapped);
      })
      .catch((err) => setError(err.message || "Failed to load compliance results."));
  }, []);

  return (
    <AppLayout>
      <PageHeader title="Compliance center" subtitle="Review policy checks, readiness, and project obligations." />

      {error ? <div className="form-message error">{error}</div> : null}

      <section className="compliance-hero panel">
        <div>
          <span className="eyebrow">Compliance workflow</span>
          <h3>Check readiness before approval and escalation.</h3>
          <p>This page is now connected to compliance results produced by the backend.</p>
        </div>
        <div className="hero-icon"><Shield size={38} /></div>
      </section>

      <section className="stack-list">
        {checks.map((check) => (
          <article key={check.name} className="list-card">
            <div className={`icon-badge ${check.tone}`}>
              {check.tone === "success" ? <CheckCircle2 size={18} /> : <CircleAlert size={18} />}
            </div>
            <div>
              <strong>{check.name}</strong>
              <p>{check.result}</p>
            </div>
          </article>
        ))}
        {!checks.length ? <div className="panel"><p>No compliance results yet. Upload a report and run analysis.</p></div> : null}
      </section>
    </AppLayout>
  );
}
