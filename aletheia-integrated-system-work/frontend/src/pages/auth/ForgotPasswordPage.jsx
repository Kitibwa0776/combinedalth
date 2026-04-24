import { useState } from "react";
import { Link } from "react-router-dom";
import { authService } from "../../services/authService";

export default function ForgotPasswordPage() {
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);

  const handleSubmit = async (event) => {
    event.preventDefault();
    try {
      const response = await authService.requestPasswordReset(email);
      setIsError(false);
      setMessage(response.message || "Reset request submitted.");
    } catch (error) {
      setIsError(true);
      setMessage(error.message || "Could not send reset request.");
    }
  };

  return (
    <div className="auth-shell simple">
      <form className="auth-card narrow" onSubmit={handleSubmit}>
        <div className="card-heading">
          <h2>Forgot password</h2>
          <p>Send a password reset request through the backend.</p>
        </div>

        <label>
          Enter your email
          <input type="email" value={email} placeholder="name@company.com" onChange={(event) => setEmail(event.target.value)} required />
        </label>

        {message ? <div className={`form-message ${isError ? "error" : "success"}`}>{message}</div> : null}

        <button className="primary-button" type="submit">Send reset link</button>

        <div className="auth-links center">
          <Link to="/login">Back to sign in</Link>
        </div>
      </form>
    </div>
  );
}
