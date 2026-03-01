from __future__ import annotations

from pathlib import Path
from typing import Dict, Any, Tuple

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from lung_cancer.data import DEFAULT_CSV_PATH, REPO_ROOT, load_dataset


MODEL_PATH = REPO_ROOT / "models" / "lung_cancer.pkl"


def build_pipeline(X: pd.DataFrame) -> Pipeline:
    numeric_features = ["AGE"]
    categorical_features = [col for col in X.columns if col not in numeric_features]

    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features),
        ]
    )

    model = LogisticRegression(max_iter=1000, random_state=42)

    return Pipeline(steps=[("preprocessor", preprocessor), ("model", model)])


def train_model(csv_path: Path | str = DEFAULT_CSV_PATH) -> Tuple[Pipeline, Dict[str, Any]]:
    X, y = load_dataset(csv_path)

    train_X, _, train_y, _ = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    pipeline = build_pipeline(train_X)
    pipeline.fit(train_X, train_y)

    metadata = {
        "feature_columns": list(X.columns),
        "model_type": pipeline.named_steps["model"].__class__.__name__,
    }
    return pipeline, metadata


def save_model(pipeline: Pipeline, metadata: Dict[str, Any], path: Path = MODEL_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"pipeline": pipeline, "metadata": metadata}, path)


def main() -> None:
    pipeline, metadata = train_model()
    save_model(pipeline, metadata)
    print(f"Model saved to {MODEL_PATH}")


if __name__ == "__main__":
    main()
