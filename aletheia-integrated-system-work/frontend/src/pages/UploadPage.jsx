import { useEffect, useState } from "react";
import { UploadCloud } from "lucide-react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { projectService } from "../services/projectService";
import { reportService } from "../services/reportService";
import { workspaceService } from "../services/workspaceService";

export default function UploadPage() {
  const [projects, setProjects] = useState([]);
  const [team, setTeam] = useState([]);
  const [form, setForm] = useState({
    project: "",
    title: "",
    documentType: "Environmental Report",
    submissionNotes: "",
    reviewer: "",
    dueDate: ""
  });
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);

  useEffect(() => {
    projectService.getAll().then(setProjects);
    workspaceService.getTeam().then(setTeam);
  }, []);

  const handleChange = (event) => {
    setForm((current) => ({ ...current, [event.target.name]: event.target.value }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    try {
      await reportService.upload({ ...form, file });
      setIsError(false);
      setMessage("Report uploaded successfully.");
      setForm({ project: "", title: "", documentType: "Environmental Report", submissionNotes: "", reviewer: "", dueDate: "" });
      setFile(null);
    } catch (err) {
      setIsError(true);
      setMessage(err.message || "Upload failed.");
    }
  };

  return (
    <AppLayout>
      <PageHeader title="Upload report" subtitle="Add a new report package for review and compliance analysis." />

      <form className="form-grid" onSubmit={handleSubmit}>
        <section className="panel">
          <label>
            Project
            <select name="project" value={form.project} onChange={handleChange} required>
              <option value="">Select project</option>
              {projects.map((project) => (
                <option key={project.id} value={project.id}>{project.name}</option>
              ))}
            </select>
          </label>

          <label>
            Report title
            <input name="title" value={form.title} onChange={handleChange} placeholder="Enter report title" required />
          </label>

          <label>
            Document type
            <select name="documentType" value={form.documentType} onChange={handleChange} required>
              <option>Environmental Report</option>
              <option>Geological Summary</option>
              <option>Inspection Response</option>
              <option>Community Engagement Record</option>
            </select>
          </label>

          <label>
            Submission notes
            <textarea name="submissionNotes" value={form.submissionNotes} onChange={handleChange} rows="5" placeholder="Briefly describe what was uploaded and what should be reviewed." />
          </label>
        </section>

        <section className="panel">
          <div className="upload-dropzone">
            <UploadCloud size={28} />
            <strong>{file ? file.name : "Choose a report file"}</strong>
            <p>PDF, DOCX, XLSX, and image uploads are supported in the integrated version.</p>
            <input type="file" onChange={(event) => setFile(event.target.files?.[0] || null)} />
          </div>

          <div className="inline-fields">
            <label>
              Reviewer
              <select name="reviewer" value={form.reviewer} onChange={handleChange}>
                <option value="">Assign reviewer</option>
                {team.map((member) => (
                  <option key={member.id} value={member.id}>{member.name}</option>
                ))}
              </select>
            </label>

            <label>
              Due date
              <input name="dueDate" type="date" value={form.dueDate} onChange={handleChange} />
            </label>
          </div>

          {message ? <div className={`form-message ${isError ? "error" : "success"}`}>{message}</div> : null}

          <button className="primary-button" type="submit">Submit upload</button>
        </section>
      </form>
    </AppLayout>
  );
}
