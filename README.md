# Lung Cancer Prediction

This repository contains a structured machine-learning workflow for lung cancer risk prediction. It provides:

- Clean modular code for data loading, training, evaluation, and inference
- Model persistence (no retraining on each run)
- Tkinter desktop GUI with validation
- FastAPI web API with a modern HTML form UI
- Evaluation reports including ROC curve and metrics

## Table of Contents

- Overview
- Architecture Diagram
- Data and Features
- Project Structure
- Setup and Environment
- Training Workflow
- Evaluation Workflow
- Inference Workflow
- UI and API Usage
- Validation Rules
- Reports and Artifacts
- Troubleshooting
- FAQ

## Overview

The system trains a classification model using the dataset in `data/lung_cancer.csv`. Training produces a saved model pipeline in `models/lung_cancer.pkl`. Evaluation generates `reports/metrics.json` and `reports/roc_curve.png`. The GUI and API load the saved model and run inference without retraining.

## Architecture Diagram

```mermaid
flowchart TD
    dataCsv[data/lung_cancer.csv] --> dataLoad[load_dataset]
    dataLoad --> split[train_test_split]
    split --> trainPipeline[train.py pipeline]
    trainPipeline --> modelFile[models/lung_cancer.pkl]
    modelFile --> predictModule[predict.py]
    predictModule --> tkUi[gui_tk.py]
    predictModule --> api[api.py]
    trainPipeline --> eval[Evaluate]
    eval --> metricsJson[reports/metrics.json]
    eval --> rocPng[reports/roc_curve.png]
```

If your Markdown viewer does not render Mermaid diagrams, here is a text version:

```
data/lung_cancer.csv -> load_dataset -> train_test_split -> train.py pipeline
train.py pipeline -> models/lung_cancer.pkl -> predict.py -> gui_tk.py
train.py pipeline -> models/lung_cancer.pkl -> predict.py -> api.py
train.py pipeline -> Evaluate -> reports/metrics.json
train.py pipeline -> Evaluate -> reports/roc_curve.png
```

## Data and Features

Dataset file: `data/lung_cancer.csv`

Target column:
- `LUNG_CANCER` with values `YES` or `NO`

Feature columns (input fields):
- `GENDER`: `M` or `F`
- `AGE`: integer
- All other risk factors are categorical with values `1` (No) or `2` (Yes):
  - `SMOKING`
  - `YELLOW_FINGERS`
  - `ANXIETY`
  - `PEER_PRESSURE`
  - `CHRONIC_DISEASE`
  - `FATIGUE`
  - `ALLERGY`
  - `WHEEZING`
  - `ALCOHOL_CONSUMING`
  - `COUGHING`
  - `SHORTNESS_OF_BREATH`
  - `SWALLOWING_DIFFICULTY`
  - `CHEST_PAIN`

## Project Structure

```
data/
  lung_cancer.csv
models/
  lung_cancer.pkl
reports/
  metrics.json
  roc_curve.png
src/
  lung_cancer/
    __init__.py
    data.py
    train.py
    evaluate.py
    predict.py
    gui_tk.py
    api.py
README.md
requirements.txt
```

## Setup and Environment

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Make sure the `src` directory is on the Python path:

Windows PowerShell:
```powershell
$env:PYTHONPATH = "src"
```

Linux/macOS:
```bash
export PYTHONPATH=src
```

## Training Workflow

Command:

```bash
python -m lung_cancer.train
```

What it does:
- Loads dataset
- Builds a preprocessing + model pipeline
- Trains on the training split
- Saves model artifact to `models/lung_cancer.pkl`

Model details:
- Preprocessing: numeric imputation for `AGE`, one-hot encoding for categorical fields
- Classifier: `LogisticRegression` with `max_iter=1000`

## Evaluation Workflow

Command:

```bash
python -m lung_cancer.evaluate
```

What it does:
- Loads dataset and model
- Predicts on a test split
- Computes metrics:
  - Accuracy
  - Precision
  - Recall
  - ROC-AUC
  - Confusion matrix
- Saves results to `reports/metrics.json` and `reports/roc_curve.png`

## Inference Workflow

Inference entry point:
- `src/lung_cancer/predict.py`

Steps:
1. Load saved model `models/lung_cancer.pkl`
2. Validate that all required fields exist
3. Predict class and probability
4. Return:
   - `label`: `0` (low risk) or `1` (risk)
   - `probability`: float between 0 and 1

## UI and API Usage

### Tkinter GUI

Run:

```bash
python -m lung_cancer.gui_tk
```

The GUI provides dropdowns for categorical fields, numeric validation for age, and a user-friendly result message.

### FastAPI Web App

Run:

```bash
python -m uvicorn lung_cancer.api:app --reload --port 8000
```

Open `http://127.0.0.1:8000` in your browser.

### REST API

`POST /predict` expects JSON:

```json
{
  "GENDER": "M",
  "AGE": 60,
  "SMOKING": 2,
  "YELLOW_FINGERS": 1,
  "ANXIETY": 1,
  "PEER_PRESSURE": 2,
  "CHRONIC_DISEASE": 1,
  "FATIGUE": 2,
  "ALLERGY": 1,
  "WHEEZING": 2,
  "ALCOHOL_CONSUMING": 1,
  "COUGHING": 2,
  "SHORTNESS_OF_BREATH": 1,
  "SWALLOWING_DIFFICULTY": 2,
  "CHEST_PAIN": 1
}
```

Response:
```json
{
  "label": 1,
  "probability": 0.83
}
```

## Validation Rules

Validation is enforced in both GUI and API:

- `GENDER` must be `M` or `F`
- `AGE` must be within the dataset min/max bounds
- All other fields must be `1` (No) or `2` (Yes)

## Reports and Artifacts

- `models/lung_cancer.pkl`: saved pipeline (preprocessing + classifier)
- `reports/metrics.json`: evaluation metrics
- `reports/roc_curve.png`: ROC curve plot

## Troubleshooting

Common issues and fixes:

- `ModuleNotFoundError: No module named 'lung_cancer'`
  - Ensure `PYTHONPATH` is set to `src`.
- `Form data requires "python-multipart" to be installed`
  - Install dependencies via `python -m pip install -r requirements.txt`.
- API not loading model
  - Run training first: `python -m lung_cancer.train`.

## FAQ

**Do I need to retrain every time?**  
No. Once `models/lung_cancer.pkl` exists, inference uses the saved model.

**Can I switch models?**  
Yes. Update `train.py` to use another estimator and retrain.

**Where are evaluation results stored?**  
`reports/metrics.json` and `reports/roc_curve.png`.
