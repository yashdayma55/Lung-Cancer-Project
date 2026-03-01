from __future__ import annotations

from pathlib import Path
from typing import Dict, Any, Tuple

import joblib
import pandas as pd

from lung_cancer.train import MODEL_PATH


def load_model(path: Path = MODEL_PATH) -> Tuple[Any, Dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found at {path}. Run `python -m lung_cancer.train` first."
        )
    artifact = joblib.load(path)
    return artifact["pipeline"], artifact["metadata"]


def validate_input(input_data: Dict[str, Any], feature_columns: list[str]) -> None:
    missing = [col for col in feature_columns if col not in input_data]
    if missing:
        raise ValueError(f"Missing fields: {', '.join(missing)}")


def predict(input_data: Dict[str, Any]) -> Dict[str, Any]:
    pipeline, metadata = load_model()
    feature_columns = metadata["feature_columns"]
    validate_input(input_data, feature_columns)

    df = pd.DataFrame([input_data], columns=feature_columns)
    proba = pipeline.predict_proba(df)[0, 1]
    label = int(pipeline.predict(df)[0])

    return {"label": label, "probability": float(proba)}
