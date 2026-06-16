import pickle
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "fare_model.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

def predict_fare(data):

    df = pd.DataFrame([data])

    prediction = model.predict(df)

    return float(prediction[0])