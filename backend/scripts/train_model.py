from __future__ import annotations

from pathlib import Path
import sys

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

CURRENT_FILE = Path(__file__).resolve()
BACKEND_DIR = CURRENT_FILE.parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import DATA_PATH, MODEL_PATH
from app.services.feature_extractor import build_feature_frame


MODEL_VERSION = "rf-url-v1"


def train() -> None:
    dataset = pd.read_csv(DATA_PATH)
    if not {"url", "label"}.issubset(dataset.columns):
        raise ValueError("Dataset must contain 'url' and 'label' columns.")

    features = build_feature_frame(dataset["url"].tolist())
    labels = dataset["label"].str.lower()

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.2,
        random_state=42,
        stratify=labels,
    )

    model = RandomForestClassifier(
        n_estimators=250,
        max_depth=12,
        min_samples_split=4,
        class_weight="balanced",
        random_state=42,
    )
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    report = classification_report(y_test, predictions)
    label_encoder = list(model.classes_)
    label_index = {label: index for index, label in enumerate(label_encoder)}

    bundle = {
        "model": model,
        "feature_names": list(features.columns),
        "label_encoder": label_encoder,
        "label_index": label_index,
        "metadata": {
            "model_version": MODEL_VERSION,
            "dataset_rows": int(len(dataset)),
        },
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(bundle, MODEL_PATH)

    print("Training complete.")
    print(f"Saved model to: {MODEL_PATH}")
    print(report)


if __name__ == "__main__":
    train()
