import os
from datetime import date

import joblib
import pandas as pd
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


BASE_DIR = os.path.dirname(__file__)
FRONTEND_DIR = os.path.join(BASE_DIR, "projects", "frontend")
MODEL_PATH = os.path.join(BASE_DIR, "projects", "model", "baseline_model.pkl")
DATASET_PATH = os.path.join(BASE_DIR, "projects", "dataset", "tata_vehicle_price_dataset_v2.csv")

app = Flask(__name__, static_folder=FRONTEND_DIR)
CORS(app)

try:
    model = joblib.load(MODEL_PATH)
    model_load_error = None
except Exception as exc:
    print(f"Error loading model: {exc}")
    model = None
    model_load_error = exc


def calculate_model_metrics():
    """Evaluate the saved model on a reproducible held-out dataset split."""
    if model is None or not os.path.exists(DATASET_PATH):
        return None

    dataset = pd.read_csv(DATASET_PATH)
    features = dataset.drop(columns=["Selling_Price"])
    target = dataset["Selling_Price"]
    _, test_features, _, test_target = train_test_split(
        features, target, test_size=0.2, random_state=42
    )
    predictions = model.predict(test_features)
    absolute_errors = (predictions - test_target).abs()
    within_ten_percent = (
        absolute_errors / test_target.replace(0, 1) <= 0.10
    ).mean() * 100

    return {
        "r2_score": round(float(r2_score(test_target, predictions)), 4),
        "mae_lakhs": round(float(mean_absolute_error(test_target, predictions)), 2),
        "within_10_percent": round(float(within_ten_percent), 1),
        "test_samples": int(len(test_target)),
    }


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/predict")
def predict_page():
    return send_from_directory(FRONTEND_DIR, "predict.html")


@app.route("/about")
def about_page():
    return send_from_directory(FRONTEND_DIR, "about.html")


@app.route("/contact")
def contact_page():
    return send_from_directory(FRONTEND_DIR, "contact.html")


@app.route("/api/predict", methods=["POST"])
def predict_api():
    if model is None:
        return jsonify({"error": "Model not loaded on server", "details": str(model_load_error)}), 500

    try:
        data = request.get_json() or {}

        current_year = date.today().year
        year = int(data.get("Year", current_year))
        if year < 1990 or year > current_year:
            return jsonify({"error": f"Year must be between 1990 and {current_year}."}), 400
        data["Car_Age"] = current_year - year

        numerical_fields = [
            "Year",
            "Car_Age",
            "Kms_Driven",
            "Owner",
            "Engine",
            "Power",
            "Efficiency",
            "Present_Price",
            "Seats",
        ]
        for key in numerical_fields:
            data[key] = float(data.get(key, 0))

        if data["Kms_Driven"] < 0 or data["Present_Price"] <= 0:
            return jsonify({"error": "Distance must be non-negative and present price must be greater than zero."}), 400

        prediction = model.predict(pd.DataFrame([data]))

        return jsonify({"predicted_price": round(float(prediction[0]), 2)})
    except Exception as exc:
        print(f"Prediction error: {exc}")
        return jsonify({"error": str(exc)}), 400


@app.route("/api/metrics")
def metrics_api():
    metrics = calculate_model_metrics()
    if metrics is None:
        return jsonify({"error": "Model or evaluation dataset is unavailable"}), 500
    return jsonify(metrics)


@app.route("/<path:path>")
def static_proxy(path):
    return send_from_directory(FRONTEND_DIR, path)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
