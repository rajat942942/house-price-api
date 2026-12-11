"""Flask API for a synthetic house-price regression baseline."""

import csv
import math
import os
from pathlib import Path

from flask import Flask, jsonify, request
from sklearn.linear_model import LinearRegression

DATA_PATH = Path(__file__).parent / "data" / "houses.csv"
FEATURES = ["area_sqft", "bedrooms", "age_years"]
APP_ENV = os.getenv("APP_ENV", "dev").lower()
if APP_ENV not in {"dev", "sit", "uat", "prod"}:
    raise ValueError("APP_ENV must be one of dev, sit, uat, prod")


def train_model():
    with DATA_PATH.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    x = [[float(row[key]) for key in FEATURES] for row in rows]
    y = [float(row["price_usd"]) for row in rows]
    return LinearRegression().fit(x, y)


MODEL = train_model()
app = Flask(__name__)


def validate(payload):
    if not isinstance(payload, dict):
        raise ValueError("JSON object required")
    values = []
    for key in FEATURES:
        value = payload.get(key)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{key} must be a number")
        if not math.isfinite(value):
            raise ValueError(f"{key} must be finite")
        if value < 0:
            raise ValueError(f"{key} must be non-negative")
        values.append(float(value))
    if not values[0] > 0:
        raise ValueError("area_sqft must be positive")
    if not 1 <= values[1] <= 10 or not values[1].is_integer():
        raise ValueError("bedrooms must be an integer between 1 and 10")
    if values[2] > 150:
        raise ValueError("age_years must not exceed 150")
    return values


@app.get("/health")
def health():
    return jsonify({"status": "ok", "environment": APP_ENV})


@app.post("/predict")
def predict():
    payload = request.get_json(silent=True)
    try:
        features = validate(payload)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    estimate = float(MODEL.predict([features])[0])
    return jsonify({"estimated_price_usd": round(estimate, 2)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")), debug=False)
