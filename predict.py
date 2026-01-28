import pandas as pd
from model_io import load_model

MODEL_PATH = "models/best_model.pkl"
model = load_model(MODEL_PATH)

def predict_placement(input_data: dict):
    df = pd.DataFrame([input_data])
    pred = model.predict(df)[0]
    return "Placed" if pred == 1 else "Not Placed"
