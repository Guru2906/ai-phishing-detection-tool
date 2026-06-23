type UrlFormProps = {
  value: string;
  loading: boolean;
  onChange: (value: string) => void;
  onSubmit: () => void;
};

export function UrlForm({ value, loading, onChange, onSubmit }: UrlFormProps) {
  return (
    <section className="panel">
      <p className="eyebrow">Real-Time URL Analysis</p>
      <h1>AI Phishing Detection Tool</h1>
      <p className="intro">
        Scan suspicious links with a trained machine learning model and inspect
        the signals that influenced the result.
      </p>

      <div className="scan-row">
        <input
          className="url-input"
          type="text"
          placeholder="Paste a URL like https://example.com/login"
          value={value}
          onChange={(event) => onChange(event.target.value)}
          onKeyDown={(event) => {
            if (event.key === "Enter") {
              onSubmit();
            }
          }}
        />
        <button className="scan-button" onClick={onSubmit} disabled={loading}>
          {loading ? "Scanning..." : "Scan URL"}
        </button>
      </div>
    </section>
  );
}

