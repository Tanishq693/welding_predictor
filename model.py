import numpy as np
import pandas as pd
import xgboost as xgb
import os
import joblib
from sklearn.model_selection import train_test_split
from pathlib import Path
import pickle
from sklearn.metrics import r2_score

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "data" / "welding_ml_dataset_100rows.csv"

df1 = pd.read_csv(csv_path)

df = df1.drop(columns=["Elongation_percent"])
X = df.iloc[:, :8]
y = df.iloc[:, 8:]

models = {}
for target in y.columns:
    y_multi = df[target]
    X_train, X_test, y_train, y_test = train_test_split(X, y_multi, test_size=0.2, random_state=42)

    model = xgb.XGBRegressor(max_depth=4, learning_rate=0.03, n_estimators=150)
    model.fit(X_train, y_train)

    # y_pred = model.predict(X_test)
    # r2 = r2_score(y_test, y_pred)
    # print(f"R² Score for {target}: {r2}")

    models[target] = model

model_path = BASE_DIR / "welding_xgb_models.pkl"
joblib.dump(models, model_path)

print("\nModels saved successfully")
print("Saved at:", model_path)