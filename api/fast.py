"""
FastAPI application for serving the taxifare model.
"""
import os

import pandas as pd
from fastapi import FastAPI

## uncomment the line when code is factorized
from src.taxifare.predict import load_model, predict, MODEL_PATH


# FastAPI instance
app = FastAPI()


## uncomment the lines bellow when code is factorized
# MODEL_PATH = "../models/linreg_pipeline.joblib"
app.state.model = load_model(MODEL_PATH)

# Root endpoint
@app.get("/")
def root():
    """Root endpoint returning a greeting."""
    return {"greeting": "hello user"}


# Dummy endpoint
# @app.get("/dummy")
# def dummy(number: int):
#     """Dummy endpoint that returns the square of the input number."""
#     return {"result": number ** 2}

@app.get("/predict")
def predict_fare(
    pickup_datetime: str,
    pickup_longitude: float,
    pickup_latitude: float,
    dropoff_longitude: float,
    dropoff_latitude: float,
    passenger_count: int,
):
    """Predict the taxi fare for a single ride."""
    X_pred = pd.DataFrame([{
        "pickup_datetime": f"{pickup_datetime} UTC",
        "pickup_longitude": pickup_longitude,
        "pickup_latitude": pickup_latitude,
        "dropoff_longitude": dropoff_longitude,
        "dropoff_latitude": dropoff_latitude,
        "passenger_count": passenger_count,
    }])

    y_pred = predict(app.state.model, X_pred)

    return {"fare": round(float(y_pred[0]), 2)}
