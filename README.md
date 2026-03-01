# Lung Cancer Prediction

This project provides a clean structure for training, evaluating, and serving a lung cancer risk prediction model. It includes:

- Training and evaluation scripts
- Saved model artifact (no retraining on every run)
- Improved Tkinter GUI with validation
- FastAPI web API and a simple web UI

## Project Structure

```
data/lung_cancer.csv
models/lung_cancer.pkl
reports/metrics.json
reports/roc_curve.png
src/lung_cancer/
```

## Setup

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

## Train Model

```bash
python -m lung_cancer.train
```

This saves the model to `models/lung_cancer.pkl`.

## Evaluate Model

```bash
python -m lung_cancer.evaluate
```

This generates `reports/metrics.json` and `reports/roc_curve.png`.

## Run Tkinter GUI

```bash
python -m lung_cancer.gui_tk
```

## Run FastAPI Web App

```bash
uvicorn lung_cancer.api:app --reload --port 8000
```

Open `http://127.0.0.1:8000` in your browser.

## API Usage

`POST /predict` expects JSON with these fields:

- `GENDER` ("M" or "F")
- `AGE` (integer)
- All other fields as integers: `1` for No, `2` for Yes

Example:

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
