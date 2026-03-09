from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Solar Power Prediction API"}

@app.post("/predict")
def predict(data: dict):

    df = pd.DataFrame([data])

    # Dummy prediction for demo
    prediction = 500

    return {"predicted_solar_power": prediction}
