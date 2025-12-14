from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from ai_service import predict_diseases

app = FastAPI()

patients = []

class Patient(BaseModel):
    patient_id: int
    name: str
    age: int
    height: float
    weight: float
    family_id: int
    family_history: int
    risks: Dict[str, str] | None = None

def calculate_bmi(height, weight):
    return weight / (height * height)

@app.post("/add_patient")
def add_patient(patient: Patient):
    bmi = calculate_bmi(patient.height, patient.weight)
    risks = predict_diseases(patient.age, bmi, patient.family_history)
    patient.risks = risks
    patients.append(patient)
    return patient

@app.get("/family/{family_id}")
def get_family(family_id: int):
    return [p for p in patients if p.family_id == family_id]

@app.post("/flag_family/{patient_id}")
def flag_family(patient_id: int):
    for p in patients:
        if p.patient_id == patient_id:
            for member in patients:
                if member.family_id == p.family_id and member.patient_id != patient_id:
                    member.risks["screening"] = "Needed"
            return {"message": "Family flagged"}
    return {"error": "Patient not found"}
