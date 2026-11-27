"""
FastAPI application for serving the taxifare model.
"""
import os

import pandas as pd
from fastapi import FastAPI

## uncomment the line when code is factorized

# from src.taxifare.predict import load_model, predict_result


# FastAPI instance
app = FastAPI()

## uncomment the lines bellow when code is factorized
# MODEL_PATH = "models/pipeline_logreg.joblib"
# model = load_model(MODEL_PATH)

# Root endpoint
@app.get("/")
def root():
    """Root endpoint returning a greeting."""
    return {"greeting": "hello user"}


# Dummy endpoint
@app.get("/dummy")
def dummy(number: int):
    """Dummy endpoint that returns the square of the input number."""
    return {"result": number ** 2}
