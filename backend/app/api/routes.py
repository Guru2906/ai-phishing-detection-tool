from typing import Dict

from fastapi import APIRouter, HTTPException

from app.schemas.prediction import ScanRequest, ScanResponse
from app.services.model_service import model_service


router = APIRouter()


@router.get("/health")
def health_check() -> Dict[str, str]:
    return {"status": "ok", "model_version": model_service.version}


@router.post("/scan", response_model=ScanResponse)
def scan_url(payload: ScanRequest) -> ScanResponse:
    try:
        result = model_service.predict_url(payload.url)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    prediction = "Phishing" if result.label == "phishing" else "Legitimate"
    return ScanResponse(
        url=payload.url,
        prediction=prediction,
        confidence=result.confidence,
        risk_score=result.risk_score,
        model_version=model_service.version,
        extracted_features=result.features,
    )
