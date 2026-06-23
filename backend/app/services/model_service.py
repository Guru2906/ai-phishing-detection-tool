from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Union

import joblib

from app.core.config import MODEL_PATH
from app.services.feature_extractor import build_feature_frame, extract_url_features


@dataclass
class PredictionResult:
    label: str
    confidence: float
    risk_score: int
    features: Dict[str, Union[float, int]]


class ModelService:
    def __init__(self, model_path=MODEL_PATH) -> None:
        self.model_path = model_path
        self.bundle = None
        self.load()

    def load(self) -> None:
        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Model file not found at {self.model_path}. Run the training script first."
            )
        self.bundle = joblib.load(self.model_path)

    @property
    def version(self) -> str:
        return self.bundle["metadata"]["model_version"]

    def predict_url(self, url: str) -> PredictionResult:
        features = extract_url_features(url)
        frame = build_feature_frame([url])
        probabilities = self.bundle["model"].predict_proba(frame)[0]
        predicted_index = int(probabilities.argmax())
        confidence = float(probabilities[predicted_index])
        label = self.bundle["label_encoder"][predicted_index]
        phishing_confidence = float(
            probabilities[self.bundle["label_index"]["phishing"]]
        )

        return PredictionResult(
            label=label,
            confidence=round(confidence, 4),
            risk_score=round(phishing_confidence * 100),
            features=features,
        )


model_service = ModelService()
