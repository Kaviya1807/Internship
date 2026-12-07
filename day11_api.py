
from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import pandas as pd

# Create FastAPI app
app = FastAPI(
    title="Student Result Prediction API",
    version="1.0.0"
)

# Load trained model once
model = joblib.load("model.joblib")

# Input validation
class StudentData(BaseModel):
    Study_Hours: float = Field(ge=0, le=24)
    Attendance: float = Field(ge=0, le=100)
    Previous_Marks: float = Field(ge=0, le=100)

# Home endpoint
@app.get("/")
def home():
    return {"message": "Student Prediction API is running!"}

# Prediction endpoint
@app.post("/predict")
def predict(data: StudentData):

    input_data = pd.DataFrame([{
        "Study_Hours": data.Study_Hours,
        "Attendance": data.Attendance,
        "Previous_Marks": data.Previous_Marks
    }])

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]
    confidence = float(max(probabilities))

    result = "Pass" if prediction == 1 else "Fail"

    return {
        "prediction": result,
        "confidence": round(confidence * 100, 2),
        "model_version": "1.0.0"
    }
