import { useEffect, useState } from "react";
import AppLayout from "../components/layout/AppLayout";
import PageHeader from "../components/common/PageHeader";
import { workspaceService } from "../services/workspaceService";

export default function HelpCenterPage() {
  const [articles, setArticles] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    workspaceService
      .getHelpArticles()
      .then(setArticles)
      .catch((err) => setError(err.message || "Failed to load help articles."));
  }, []);

  return (
    <AppLayout>
      <PageHeader title="Help center" subtitle="Common tasks and onboarding guidance for users." />
      {error ? <div className="form-message error">{error}</div> : null}

      <section className="card-grid">
        {articles.map((article) => (
          <article key={article.id} className="panel">
            <h3>{article.title}</h3>
            <p>{article.body}</p>
          </article>
        ))}
      </section>
    </AppLayout>
  );
}
