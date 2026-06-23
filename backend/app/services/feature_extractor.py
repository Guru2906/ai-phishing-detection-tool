from __future__ import annotations

import math
import re
from typing import Dict, List, Union
from urllib.parse import urlparse

import pandas as pd


SHORTENER_PATTERN = re.compile(
    r"(bit\.ly|tinyurl\.com|goo\.gl|t\.co|ow\.ly|rb\.gy|is\.gd|cutt\.ly)",
    re.IGNORECASE,
)
SUSPICIOUS_TOKENS = {
    "login",
    "verify",
    "update",
    "secure",
    "account",
    "banking",
    "signin",
    "confirm",
    "unlock",
    "password",
    "free",
    "bonus",
}


def normalize_url(url: str) -> str:
    candidate = url.strip()
    if not candidate.startswith(("http://", "https://")):
        candidate = f"http://{candidate}"
    return candidate


def extract_url_features(url: str) -> Dict[str, Union[float, int]]:
    normalized = normalize_url(url)
    parsed = urlparse(normalized)
    host = parsed.netloc.lower()
    path = parsed.path.lower()
    query = parsed.query.lower()
    full = f"{host}{path}?{query}"

    digits = sum(char.isdigit() for char in full)
    specials = sum(not char.isalnum() for char in full)
    subdomains = max(host.count(".") - 1, 0) if host else 0
    tokens = re.split(r"[^a-z0-9]+", full)
    token_hits = sum(token in SUSPICIOUS_TOKENS for token in tokens if token)

    return {
        "url_length": len(normalized),
        "host_length": len(host),
        "path_length": len(path),
        "query_length": len(query),
        "digit_count": digits,
        "special_count": specials,
        "hyphen_count": full.count("-"),
        "dot_count": full.count("."),
        "slash_count": normalized.count("/"),
        "at_symbol": int("@" in normalized),
        "https_token_in_url": int("https" in path or "https" in query),
        "ip_address_like": int(bool(re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", host))),
        "shortener_detected": int(bool(SHORTENER_PATTERN.search(host))),
        "subdomain_count": subdomains,
        "suspicious_token_count": token_hits,
        "entropy": round(_shannon_entropy(full), 4),
    }


def build_feature_frame(urls: List[str]) -> pd.DataFrame:
    return pd.DataFrame([extract_url_features(url) for url in urls])


def _shannon_entropy(text: str) -> float:
    if not text:
        return 0.0
    counts = [text.count(char) / len(text) for char in set(text)]
    return -sum(prob * math.log2(prob) for prob in counts)
