def predict_diseases(age, bmi, family_history):
    risks = {}

    # Diabetes
    if age >= 45 and family_history == 1:
        risks["diabetes"] = "High"
    elif age >= 30:
        risks["diabetes"] = "Medium"
    else:
        risks["diabetes"] = "Low"

    # Obesity
    if bmi >= 30:
        risks["obesity"] = "High"
    elif bmi >= 25:
        risks["obesity"] = "Medium"
    else:
        risks["obesity"] = "Low"

    # Heart Disease
    if age >= 50 and bmi >= 28:
        risks["heart_disease"] = "High"
    elif age >= 40:
        risks["heart_disease"] = "Medium"
    else:
        risks["heart_disease"] = "Low"

    return risks
