import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import StatusBadge from "../components/common/StatusBadge";
import { complianceService } from "../services/complianceService";
import { projectService } from "../services/projectService";
import { reportService } from "../services/reportService";

export default function ProjectDetailsPage() {
  const { projectId } = useParams();
  const [project, setProject] = useState(null);
  const [reports, setReports] = useState([]);
  const [results, setResults] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const load = async () => {
      try {
        const [projectData, reportData, resultData] = await Promise.all([
          projectService.getById(projectId),
          reportService.getAll({ project: projectId }),
          complianceService.getAll({ project: projectId })
        ]);
        setProject(projectData);
        setReports(reportData);
        setResults(resultData);
      } catch (err) {
        setError(err.message || "Failed to load project details.");
      }
    };

    load();
  }, [projectId]);

  if (!project) {
    return (
      <AppLayout>
        <div className="panel">
          <h3>{error || "Loading project..."}</h3>
        </div>
      </AppLayout>
    );
  }

  const latestResult = results[0];

  return (
    <AppLayout>
      <PageHeader title={project.name} subtitle={`${project.company} · ${project.location}`} action={<StatusBadge value={project.status} />} />

      <section className="details-grid">
        <article className="panel">
          <h3>Overview</h3>
          <div className="details-list">
            <div><span>Project ID</span><strong>{project.projectCode}</strong></div>
            <div><span>Mineral</span><strong>{project.mineral}</strong></div>
            <div><span>Phase</span><strong>{project.phase}</strong></div>
            <div><span>Owner</span><strong>{project.owner}</strong></div>
            <div><span>Risk level</span><strong>{project.riskLevel}</strong></div>
            <div><span>Last updated</span><strong>{project.lastUpdated}</strong></div>
          </div>
        </article>

        <article className="panel">
          <h3>Compliance snapshot</h3>
          <div className="score-panel">
            <strong>{project.complianceScore}%</strong>
            <p>Current compliance score</p>
          </div>

          <div className="progress-track large">
            <div className="progress-fill" style={{ width: `${project.complianceScore}%` }} />
          </div>

          <div className="info-chip-row">
            <span className="info-chip">{project.reports} reports</span>
            <span className="info-chip">{project.pendingActions} pending actions</span>
            <span className="info-chip">{project.riskLevel} risk</span>
          </div>
        </article>
      </section>

      <section className="split-grid">
        <article className="panel">
          <h3>Summary</h3>
          <p>{project.summary}</p>
        </article>

        <article className="panel">
          <h3>Key findings</h3>
          <ul className="bullet-list">
            {(project.keyFindings || []).map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </article>
      </section>

      <section className="split-grid">
        <article className="panel">
          <div className="panel-header">
            <h3>Recent reports</h3>
          </div>
          <div className="stack-list">
            {reports.map((report) => (
              <div key={report.id} className="list-card">
                <div>
                  <strong>{report.title}</strong>
                  <p>{report.documentType || "General report"}</p>
                </div>
                <span className="info-chip">{report.status}</span>
              </div>
            ))}
            {!reports.length ? <div className="list-card muted"><p>No reports yet.</p></div> : null}
          </div>
        </article>

        <article className="panel">
          <div className="panel-header">
            <h3>Latest compliance run</h3>
          </div>
          {latestResult ? (
            <div className="details-list compact">
              <div><span>Status</span><strong>{latestResult.complianceLevel}</strong></div>
              <div><span>Score</span><strong>{latestResult.overallScore}%</strong></div>
              <div><span>Rules passed</span><strong>{latestResult.rulesPassed}</strong></div>
              <div><span>Rules failed</span><strong>{latestResult.rulesFailed}</strong></div>
            </div>
          ) : (
            <p>No compliance result yet.</p>
          )}
        </article>
      </section>

      <section className="panel">
        <div className="panel-header">
          <h3>Actions</h3>
          <Link className="ghost-button small" to="/upload">Upload follow-up report</Link>
        </div>
        <div className="action-row">
          <button className="primary-button" type="button">Start review</button>
          <button className="ghost-button" type="button">Assign team member</button>
          <button className="ghost-button" type="button">Export summary</button>
        </div>
      </section>
    </AppLayout>
  );
}
