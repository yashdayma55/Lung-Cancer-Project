from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

import joblib
import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split

from lung_cancer.data import DEFAULT_CSV_PATH, REPO_ROOT, load_dataset
from lung_cancer.train import MODEL_PATH, train_model, save_model


REPORTS_DIR = REPO_ROOT / "reports"
METRICS_PATH = REPORTS_DIR / "metrics.json"
ROC_PATH = REPORTS_DIR / "roc_curve.png"


def load_or_train_model():
    if MODEL_PATH.exists():
        artifact = joblib.load(MODEL_PATH)
        return artifact["pipeline"]
    pipeline, metadata = train_model()
    save_model(pipeline, metadata)
    return pipeline


def evaluate(csv_path: Path | str = DEFAULT_CSV_PATH) -> Dict[str, Any]:
    X, y = load_dataset(csv_path)
    train_X, test_X, train_y, test_y = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    pipeline = load_or_train_model()

    y_pred = pipeline.predict(test_X)
    y_proba = pipeline.predict_proba(test_X)[:, 1]

    metrics = {
        "accuracy": accuracy_score(test_y, y_pred),
        "precision": precision_score(test_y, y_pred, zero_division=0),
        "recall": recall_score(test_y, y_pred, zero_division=0),
        "roc_auc": roc_auc_score(test_y, y_proba),
        "confusion_matrix": confusion_matrix(test_y, y_pred).tolist(),
    }

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    with METRICS_PATH.open("w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    fpr, tpr, _ = roc_curve(test_y, y_proba)
    plt.figure(figsize=(6, 4))
    plt.plot(fpr, tpr, label=f"AUC={metrics['roc_auc']:.3f}")
    plt.plot([0, 1], [0, 1], linestyle="--")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curve")
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(ROC_PATH)
    plt.close()

    return metrics


def main() -> None:
    metrics = evaluate()
    print(f"Metrics saved to {METRICS_PATH}")
    print(metrics)


if __name__ == "__main__":
    main()
