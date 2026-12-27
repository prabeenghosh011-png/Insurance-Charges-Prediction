from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request

HERE = Path(__file__).parent
app = Flask(__name__, static_folder=str(HERE.parent / "frontend"), static_url_path="")
saved = joblib.load(HERE / "model.pkl")

LIMITS = {"age": (18, 64), "bmi": (15, 55), "children": (0, 5)}
CHOICES = {
    "sex": ["male", "female"],
    "smoker": ["no", "yes"],
    "region": ["northeast", "northwest", "southeast", "southwest"],
}


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.post("/predict")
def predict():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Send the details as JSON."), 400

    numbers = {}
    for name, (low, high) in LIMITS.items():
        try:
            value = float(data.get(name))
        except (TypeError, ValueError):
            return jsonify(error=f"Enter a number for {name}."), 400
        if not low <= value <= high:
            return jsonify(error=f"{name} must be between {low} and {high}."), 400
        numbers[name] = int(value)

    for name, options in CHOICES.items():
        if data.get(name) not in options:
            return jsonify(error=f"Choose a valid {name}."), 400

    row = pd.DataFrame([{
        "age": numbers["age"],
        "is_female": int(data["sex"] == "female"),
        "bmi": numbers["bmi"],
        "children": numbers["children"],
        "is_smoker": int(data["smoker"] == "yes"),
        "region_southeast": int(data["region"] == "southeast"),
        "bmi_category_Obese": int(numbers["bmi"] >= 30),
    }])
    cols = list(LIMITS)
    row[cols] = saved["scaler"].transform(row[cols])

    charges = max(0.0, float(saved["model"].predict(row)[0]))
    return jsonify(charges=round(charges, 2))

@app.after_request
def allow_html_file(response):
    # lets a double-clicked index.html talk to this server
    response.headers["Access-Control-Allow-Origin"] = "null"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

if __name__ == "__main__":
    app.run(debug=True)
