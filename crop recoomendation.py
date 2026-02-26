# app.py
import os
import joblib
from flask import Flask, render_template, request, jsonify
from recommender import rule_based_recommend

app = Flask(__name__)

MODEL_PATH = os.path.join("model", "model.joblib")
ENCODERS_PATH = os.path.join("model", "encoders.joblib")

model = None
encoders = None
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    
# Try to load trained model and encoders if they exist
if os.path.exists(MODEL_PATH) and os.path.exists(ENCODERS_PATH):
    try:
        model = joblib.load(MODEL_PATH)
        encoders = joblib.load(ENCODERS_PATH)
        print("Loaded trained model and encoders.")
    except Exception as e:
        print("Failed to load model:", e)
        model = None
        encoders = None
else:
    print("No trained model found. Using rule-based fallback.")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json() or {}
    season = data.get("season", "").strip().lower()
    soil = data.get("soil", "").strip().lower()
    rainfall = data.get("rainfall")  # may be number or string
    temperature = data.get("temperature")

    # Basic validation
    if not season or not soil:
        return jsonify({"error": "Provide season and soil."}), 400

    # If model available, use it
    if model is not None and encoders is not None:
        try:
            # Prepare features: season, soil, rainfall, temperature
            # Encoders is a dict of LabelEncoders or similar for season/soil/crop mapping
            from sklearn.preprocessing import LabelEncoder
            import numpy as np

            # Ensure numeric values
            try:
                rf_val = float(rainfall) if rainfall is not None and rainfall != "" else 0.0
            except:
                rf_val = 0.0
            try:
                temp_val = float(temperature) if temperature is not None and temperature != "" else 0.0
            except:
                temp_val = 0.0

            # Encode season and soil with saved encoders
            season_le = encoders.get("season")
            soil_le = encoders.get("soil")
            crop_le = encoders.get("crop")  # to decode label back to crop

            s_enc = season_le.transform([season])[0] if season_le is not None else 0
            so_enc = soil_le.transform([soil])[0] if soil_le is not None else 0

            X = [[s_enc, so_enc, rf_val, temp_val]]
            pred_label = model.predict(X)[0]
            # decode label to crop
            crop_name = crop_le.inverse_transform([pred_label])[0] if crop_le is not None else str(pred_label)

            return jsonify({"recommendation": crop_name, "source": "model"})
        except Exception as e:
            # If anything fails, fallback to rule-based
            print("Model prediction failed:", e)

    # Fallback: rule-based
    recommendation = rule_based_recommend(season, soil, rainfall, temperature)
    return jsonify({"recommendation": recommendation, "source": "rules"})


if __name__ == "__main__":
    # Run flask dev server on port 5000
    app.run(host="127.0.0.1", port=5000, debug=True)
