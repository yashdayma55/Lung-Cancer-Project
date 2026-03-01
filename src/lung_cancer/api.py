from __future__ import annotations

from typing import Any, Dict

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field, validator

from lung_cancer.data import get_age_bounds
from lung_cancer.predict import predict


app = FastAPI(title="Lung Cancer Prediction API")
MIN_AGE, MAX_AGE = get_age_bounds()


class PredictionInput(BaseModel):
    gender: str = Field(..., alias="GENDER")
    age: int = Field(..., alias="AGE")
    smoking: int = Field(..., alias="SMOKING")
    yellow_fingers: int = Field(..., alias="YELLOW_FINGERS")
    anxiety: int = Field(..., alias="ANXIETY")
    peer_pressure: int = Field(..., alias="PEER_PRESSURE")
    chronic_disease: int = Field(..., alias="CHRONIC_DISEASE")
    fatigue: int = Field(..., alias="FATIGUE")
    allergy: int = Field(..., alias="ALLERGY")
    wheezing: int = Field(..., alias="WHEEZING")
    alcohol_consuming: int = Field(..., alias="ALCOHOL_CONSUMING")
    coughing: int = Field(..., alias="COUGHING")
    shortness_of_breath: int = Field(..., alias="SHORTNESS_OF_BREATH")
    swallowing_difficulty: int = Field(..., alias="SWALLOWING_DIFFICULTY")
    chest_pain: int = Field(..., alias="CHEST_PAIN")

    @validator("gender")
    def validate_gender(cls, value: str) -> str:
        value = value.upper()
        if value not in {"M", "F"}:
            raise ValueError("Gender must be M or F")
        return value

    @validator(
        "smoking",
        "yellow_fingers",
        "anxiety",
        "peer_pressure",
        "chronic_disease",
        "fatigue",
        "allergy",
        "wheezing",
        "alcohol_consuming",
        "coughing",
        "shortness_of_breath",
        "swallowing_difficulty",
        "chest_pain",
    )
    def validate_yes_no(cls, value: int) -> int:
        if value not in {1, 2}:
            raise ValueError("Value must be 1 (No) or 2 (Yes)")
        return value

    @validator("age")
    def validate_age(cls, value: int) -> int:
        if value < MIN_AGE or value > MAX_AGE:
            raise ValueError(f"Age must be between {MIN_AGE} and {MAX_AGE}")
        return value

    def to_payload(self) -> Dict[str, Any]:
        return {
            "GENDER": self.gender,
            "AGE": self.age,
            "SMOKING": self.smoking,
            "YELLOW_FINGERS": self.yellow_fingers,
            "ANXIETY": self.anxiety,
            "PEER_PRESSURE": self.peer_pressure,
            "CHRONIC_DISEASE": self.chronic_disease,
            "FATIGUE": self.fatigue,
            "ALLERGY": self.allergy,
            "WHEEZING": self.wheezing,
            "ALCOHOL_CONSUMING": self.alcohol_consuming,
            "COUGHING": self.coughing,
            "SHORTNESS_OF_BREATH": self.shortness_of_breath,
            "SWALLOWING_DIFFICULTY": self.swallowing_difficulty,
            "CHEST_PAIN": self.chest_pain,
        }


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return f"""
    <html>
        <head>
            <title>Lung Cancer Predictor</title>
            <style>
                :root {{
                    color-scheme: light;
                    font-family: "Segoe UI", Tahoma, Arial, sans-serif;
                }}
                * {{
                    box-sizing: border-box;
                }}
                body {{
                    margin: 0;
                    background: linear-gradient(180deg, #f1f5ff 0%, #f8fafc 100%);
                    color: #0f172a;
                }}
                .container {{
                    max-width: 1100px;
                    margin: 32px auto;
                    padding: 24px;
                    display: grid;
                    gap: 20px;
                }}
                .hero {{
                    background: #0f172a;
                    color: white;
                    border-radius: 18px;
                    padding: 26px;
                    display: grid;
                    gap: 8px;
                    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.2);
                }}
                .hero h1 {{
                    margin: 0;
                    font-size: 28px;
                }}
                .hero p {{
                    margin: 0;
                    color: #cbd5f5;
                }}
                .card {{
                    background: #ffffff;
                    border-radius: 16px;
                    box-shadow: 0 10px 26px rgba(15, 23, 42, 0.08);
                    padding: 24px;
                }}
                .grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
                    gap: 16px;
                }}
                .section-title {{
                    margin: 0 0 12px 0;
                    font-size: 18px;
                }}
                .field {{
                    background: #f8fafc;
                    border-radius: 12px;
                    padding: 12px;
                    border: 1px solid #e2e8f0;
                }}
                label {{
                    display: block;
                    font-weight: 600;
                    margin-bottom: 6px;
                }}
                input, select {{
                    width: 100%;
                    padding: 10px 12px;
                    border: 1px solid #cbd5f5;
                    border-radius: 10px;
                    font-size: 14px;
                    background: white;
                }}
                .helper {{
                    font-size: 12px;
                    color: #64748b;
                    margin-top: 4px;
                }}
                .actions {{
                    display: flex;
                    gap: 12px;
                    align-items: center;
                    margin-top: 12px;
                }}
                button {{
                    background: #2563eb;
                    border: none;
                    color: white;
                    padding: 12px 18px;
                    border-radius: 10px;
                    font-weight: 600;
                    cursor: pointer;
                }}
                button.secondary {{
                    background: #e2e8f0;
                    color: #1f2937;
                }}
                button:hover {{
                    opacity: 0.95;
                }}
                .note {{
                    margin-top: 12px;
                    background: #eef2ff;
                    padding: 12px;
                    border-radius: 10px;
                    color: #4338ca;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="hero">
                    <h1>Lung Cancer Prediction</h1>
                    <p>Fill in the risk factors to estimate probability.</p>
                </div>
                <div class="card">
                    <form action="/predict-form" method="post">
                        <h2 class="section-title">Patient Basics</h2>
                        <div class="grid">
                            <div class="field">
                                <label>Gender</label>
                                <select name="GENDER" required>
                                    <option value="">Select</option>
                                    <option value="M">Male</option>
                                    <option value="F">Female</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Age</label>
                                <input type="number" name="AGE" min="{MIN_AGE}" max="{MAX_AGE}" required />
                                <div class="helper">Range: {MIN_AGE}-{MAX_AGE}</div>
                            </div>
                        </div>

                        <h2 class="section-title" style="margin-top:20px;">Risk Factors</h2>
                        <div class="grid">
                            <div class="field">
                                <label>Smoking</label>
                                <select name="SMOKING" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Yellow Fingers</label>
                                <select name="YELLOW_FINGERS" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Anxiety</label>
                                <select name="ANXIETY" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Peer Pressure</label>
                                <select name="PEER_PRESSURE" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Chronic Disease</label>
                                <select name="CHRONIC_DISEASE" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Fatigue</label>
                                <select name="FATIGUE" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Allergy</label>
                                <select name="ALLERGY" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Wheezing</label>
                                <select name="WHEEZING" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Alcohol Consuming</label>
                                <select name="ALCOHOL_CONSUMING" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Coughing</label>
                                <select name="COUGHING" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Shortness of Breath</label>
                                <select name="SHORTNESS_OF_BREATH" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Swallowing Difficulty</label>
                                <select name="SWALLOWING_DIFFICULTY" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                            <div class="field">
                                <label>Chest Pain</label>
                                <select name="CHEST_PAIN" required>
                                    <option value="">Select</option>
                                    <option value="1">No</option>
                                    <option value="2">Yes</option>
                                </select>
                            </div>
                        </div>

                        <div class="actions">
                            <button type="submit">Predict</button>
                            <button type="reset" class="secondary">Clear</button>
                        </div>
                        <div class="note">
                            All yes/no fields use 1 = No, 2 = Yes.
                        </div>
                    </form>
                </div>
            </div>
        </body>
    </html>
    """


@app.post("/predict")
def predict_json(payload: PredictionInput) -> Dict[str, Any]:
    return predict(payload.to_payload())


@app.post("/predict-form", response_class=HTMLResponse)
def predict_form(
    gender: str = Form(..., alias="GENDER"),
    age: int = Form(..., alias="AGE"),
    smoking: int = Form(..., alias="SMOKING"),
    yellow_fingers: int = Form(..., alias="YELLOW_FINGERS"),
    anxiety: int = Form(..., alias="ANXIETY"),
    peer_pressure: int = Form(..., alias="PEER_PRESSURE"),
    chronic_disease: int = Form(..., alias="CHRONIC_DISEASE"),
    fatigue: int = Form(..., alias="FATIGUE"),
    allergy: int = Form(..., alias="ALLERGY"),
    wheezing: int = Form(..., alias="WHEEZING"),
    alcohol_consuming: int = Form(..., alias="ALCOHOL_CONSUMING"),
    coughing: int = Form(..., alias="COUGHING"),
    shortness_of_breath: int = Form(..., alias="SHORTNESS_OF_BREATH"),
    swallowing_difficulty: int = Form(..., alias="SWALLOWING_DIFFICULTY"),
    chest_pain: int = Form(..., alias="CHEST_PAIN"),
) -> str:
    input_model = PredictionInput(
        GENDER=gender,
        AGE=age,
        SMOKING=smoking,
        YELLOW_FINGERS=yellow_fingers,
        ANXIETY=anxiety,
        PEER_PRESSURE=peer_pressure,
        CHRONIC_DISEASE=chronic_disease,
        FATIGUE=fatigue,
        ALLERGY=allergy,
        WHEEZING=wheezing,
        ALCOHOL_CONSUMING=alcohol_consuming,
        COUGHING=coughing,
        SHORTNESS_OF_BREATH=shortness_of_breath,
        SWALLOWING_DIFFICULTY=swallowing_difficulty,
        CHEST_PAIN=chest_pain,
    )
    result = predict(input_model.to_payload())
    label = "Risk of lung cancer" if result["label"] == 1 else "Low risk"
    percent = f"{result['probability'] * 100:.1f}%"
    return f"""
    <html>
        <head>
            <title>Prediction Result</title>
            <style>
                body {{
                    margin: 0;
                    background: #f5f7fb;
                    font-family: "Segoe UI", Tahoma, Arial, sans-serif;
                }}
                .wrap {{
                    max-width: 720px;
                    margin: 40px auto;
                    padding: 24px;
                }}
                .card {{
                    background: white;
                    border-radius: 16px;
                    padding: 24px;
                    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
                }}
                .result {{
                    font-size: 22px;
                    margin-bottom: 8px;
                }}
                a {{
                    display: inline-block;
                    margin-top: 16px;
                    text-decoration: none;
                    color: #2563eb;
                }}
            </style>
        </head>
        <body>
            <div class="wrap">
                <div class="card">
                    <div class="result">{label}</div>
                    <div>Probability: {percent}</div>
                    <a href="/">Back</a>
                </div>
            </div>
        </body>
    </html>
    """
