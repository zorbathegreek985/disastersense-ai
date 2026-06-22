import os

import joblib
import pandas as pd

MODEL_PATH = os.path.join(
    os.path.dirname(__file__), "flood_model.pkl"
)

_model = None


def _load_model():
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(MODEL_PATH)
        _model = joblib.load(MODEL_PATH)
    return _model


def predict_risk(
    rainfall: float,
    humidity: float,
    terrain_risk: float,
    flood_frequency: float,
) -> float:
    """Predict flood risk score (0–100) from weather and terrain features."""
    model = _load_model()

    input_data = pd.DataFrame({
        "rainfall": [rainfall],
        "humidity": [humidity],
        "terrain_risk": [terrain_risk],
        "flood_frequency": [flood_frequency],
    })

    prediction = model.predict(input_data)
    return round(float(prediction[0]), 2)
