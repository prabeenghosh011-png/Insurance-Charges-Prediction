"""Same preprocessing and model as the notebook. Run once to create model.pkl."""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).parent
NUMERIC = ["age", "bmi", "children"]

df = pd.read_csv(HERE / "insurance.csv").drop_duplicates()
X = pd.DataFrame({
    "age": df["age"],
    "is_female": (df["sex"] == "female").astype(int),
    "bmi": df["bmi"].astype(int),  # the notebook turns BMI into a whole number
    "children": df["children"],
    "is_smoker": (df["smoker"] == "yes").astype(int),
    "region_southeast": (df["region"] == "southeast").astype(int),
    "bmi_category_Obese": (df["bmi"].astype(int) >= 30).astype(int),
})
y = df["charges"].astype(int)

scaler = StandardScaler()
X[NUMERIC] = scaler.fit_transform(X[NUMERIC])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)

pred = model.predict(X_test)
print(f"R2 score: {r2_score(y_test, pred):.3f}")
print(f"Mean absolute error: {mean_absolute_error(y_test, pred):.0f}")

joblib.dump({"model": model, "scaler": scaler}, HERE / "model.pkl")
print("Saved model.pkl")
