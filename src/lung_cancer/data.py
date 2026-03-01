from __future__ import annotations

from pathlib import Path
from typing import Tuple

import pandas as pd


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV_PATH = REPO_ROOT / "data" / "lung_cancer.csv"
TARGET_COLUMN = "LUNG_CANCER"


def _clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = df.columns.str.strip().str.replace(" ", "_")
    return df


def load_raw(csv_path: Path | str = DEFAULT_CSV_PATH) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    return _clean_columns(df)


def split_features_target(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Missing target column: {TARGET_COLUMN}")

    df = df.copy()
    df[TARGET_COLUMN] = (
        df[TARGET_COLUMN]
        .replace({"YES": 1, "NO": 0, "Yes": 1, "No": 0})
        .astype(int)
    )
    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]
    return X, y


def load_dataset(csv_path: Path | str = DEFAULT_CSV_PATH) -> Tuple[pd.DataFrame, pd.Series]:
    df = load_raw(csv_path)
    return split_features_target(df)


def get_age_bounds(csv_path: Path | str = DEFAULT_CSV_PATH) -> Tuple[int, int]:
    df = load_raw(csv_path)
    if "AGE" not in df.columns:
        raise ValueError("AGE column missing in dataset")
    return int(df["AGE"].min()), int(df["AGE"].max())
