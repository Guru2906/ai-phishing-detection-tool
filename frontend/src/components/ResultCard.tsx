import type { ScanResponse } from "../services/api";

type ResultCardProps = {
  result: ScanResponse | null;
  error: string;
};

export function ResultCard({ result, error }: ResultCardProps) {
  if (error) {
    return <section className="panel error-panel">{error}</section>;
  }

  if (!result) {
    return (
      <section className="panel muted-panel">
        Results will appear here after you scan a URL.
      </section>
    );
  }

  const isPhishing = result.prediction === "Phishing";

  return (
    <section className={`panel result-panel ${isPhishing ? "danger" : "safe"}`}>
      <div className="result-head">
        <div>
          <p className="eyebrow">Prediction</p>
          <h2>{result.prediction}</h2>
        </div>
        <div className="score-chip">{result.risk_score}/100 risk</div>
      </div>

      <div className="stats-grid">
        <article>
          <span>Confidence</span>
          <strong>{Math.round(result.confidence * 100)}%</strong>
        </article>
        <article>
          <span>Model</span>
          <strong>{result.model_version}</strong>
        </article>
      </div>

      <p className="scanned-url">{result.url}</p>

      <div className="feature-grid">
        {Object.entries(result.extracted_features).map(([key, value]) => (
          <article key={key}>
            <span>{key.replaceAll("_", " ")}</span>
            <strong>{value}</strong>
          </article>
        ))}
      </div>
    </section>
  );
}

