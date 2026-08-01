from pathlib import Path
import joblib
import numpy as np
import sklearn

print("NumPy:", np.__version__)
print("Sklearn:", sklearn.__version__)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models"

print("Loading model...")

model = joblib.load(MODEL_PATH / "btc_rf_model.pkl")

print("SUCCESS!")
print(type(model))