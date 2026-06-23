export type ScanResponse = {
  url: string;
  prediction: string;
  confidence: number;
  risk_score: number;
  model_version: string;
  extracted_features: Record<string, number>;
};

const API_BASE_URL = "http://127.0.0.1:8000/api";

export async function scanUrl(url: string): Promise<ScanResponse> {
  const response = await fetch(`${API_BASE_URL}/scan`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ url }),
  });

  if (!response.ok) {
    const errorPayload = await response.json().catch(() => null);
    throw new Error(errorPayload?.detail ?? "Unable to scan the provided URL.");
  }

  return response.json();
}

