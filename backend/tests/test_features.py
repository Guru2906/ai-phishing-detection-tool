from app.services.feature_extractor import extract_url_features


def test_extract_url_features_basic_counts() -> None:
    features = extract_url_features("http://secure-login.example.com/account/update")

    assert features["subdomain_count"] >= 1
    assert features["suspicious_token_count"] >= 2
    assert features["url_length"] > 10

