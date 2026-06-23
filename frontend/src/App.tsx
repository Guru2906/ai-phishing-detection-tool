import { useState } from "react";

import { ResultCard } from "./components/ResultCard";
import { UrlForm } from "./components/UrlForm";
import { scanUrl, type ScanResponse } from "./services/api";

const demoUrls = [
  "https://www.google.com",
  "http://verify-account-security-login.com/update",
];

export default function App() {
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState<ScanResponse | null>(null);

  async function handleScan() {
    if (!url.trim()) {
      setError("Please enter a URL before scanning.");
      setResult(null);
      return;
    }

    try {
      setLoading(true);
      setError("");
      const data = await scanUrl(url.trim());
      setResult(data);
    } catch (scanError) {
      setResult(null);
      setError(
        scanError instanceof Error
          ? scanError.message
          : "Something went wrong while scanning the URL.",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="app-shell">
      <div className="backdrop backdrop-one" />
      <div className="backdrop backdrop-two" />

      <section className="content">
        <UrlForm
          value={url}
          loading={loading}
          onChange={setUrl}
          onSubmit={handleScan}
        />

        <div className="demo-row">
          {demoUrls.map((demoUrl) => (
            <button
              key={demoUrl}
              className="demo-chip"
              onClick={() => setUrl(demoUrl)}
            >
              {demoUrl}
            </button>
          ))}
        </div>

        <ResultCard result={result} error={error} />
      </section>
    </main>
  );
}

