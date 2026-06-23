from typing import Dict, Union

from pydantic import BaseModel, Field


class ScanRequest(BaseModel):
    url: str = Field(..., min_length=5, examples=["https://secure-payments-example.com/login"])


class ScanResponse(BaseModel):
    url: str
    prediction: str
    confidence: float
    risk_score: int
    model_version: str
    extracted_features: Dict[str, Union[float, int]]
