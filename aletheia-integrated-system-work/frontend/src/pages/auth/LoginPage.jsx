import { Lock, Mail, Shield } from "lucide-react";
import { useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";

export default function LoginPage() {
  const navigate = useNavigate();
  const location = useLocation();
  const { login } = useAuth();
  const [form, setForm] = useState({ email: "", password: "" });
  const [message, setMessage] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (event) => {
    setForm((current) => ({ ...current, [event.target.name]: event.target.value }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitting(true);
    const response = await login(form);
    if (response.success) {
      navigate(location.state?.from || "/dashboard");
    } else {
      setMessage(response.message);
    }
    setSubmitting(false);
  };

  return (
    <div className="auth-shell">
      <section className="auth-panel">
        <div className="auth-copy">
          <span className="eyebrow">Integrated Frontend</span>
          <h1>Aletheia AI</h1>
          <p>Mining compliance workspace connected to a Django API with authentication, projects, reporting, analytics, notifications, settings, and admin support.</p>

          <div className="feature-list">
            <div><Shield size={18} /><span>JWT authentication and protected routes</span></div>
            <div><Mail size={18} /><span>Projects, notifications, and settings from the backend</span></div>
            <div><Lock size={18} /><span>Seeded demo users available after backend setup</span></div>
          </div>
        </div>

        <form className="auth-card" onSubmit={handleSubmit}>
          <div className="card-heading">
            <h2>Sign in</h2>
            <p>Use a seeded backend account or register a new one.</p>
          </div>

          <label>
            Email address
            <input name="email" type="email" value={form.email} onChange={handleChange} placeholder="name@company.com" required />
          </label>

          <label>
            Password
            <input name="password" type="password" value={form.password} onChange={handleChange} placeholder="Enter your password" required />
          </label>

          {message ? <div className="form-message error">{message}</div> : null}

          <button className="primary-button" type="submit" disabled={submitting}>
            {submitting ? "Signing in..." : "Sign in"}
          </button>

          <div className="auth-links">
            <Link to="/forgot-password">Forgot password?</Link>
            <Link to="/register">Create account</Link>
          </div>

          <div className="demo-box">
            <strong>Seeded demo emails</strong>
            <ul>
              <li>2300810607@std.kyu.ac.ug</li>
              <li>officer@mining.ug</li>
              <li>manager@mining.ug</li>
              <li>auditor@mining.ug</li>
            </ul>
            <p>Password after seeding: <strong>Password123!</strong></p>
          </div>
        </form>
      </section>
    </div>
  );
}
