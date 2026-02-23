import os
import joblib
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
model_path = BASE_DIR / "welding_xgb_models.pkl"
models = joblib.load(model_path)

def predict_welding_parameter(input_data):
    input_array = np.array(input_data).reshape(1, -1)

    predictions = {}

    for target, model in models.items():
        pred = model.predict(input_array)[0]
        predictions[target] = float(pred)

    return predictions

# if __name__ == "__main__":
#     sample_input = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
#     prediction = predict(sample_input)
#     print("Predicted values:", prediction)
