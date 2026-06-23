from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "phishing_detector.joblib"
DATA_PATH = BASE_DIR / "data" / "url_dataset_sample.csv"

