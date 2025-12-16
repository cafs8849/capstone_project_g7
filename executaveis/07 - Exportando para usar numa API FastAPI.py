import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "modelo_xgb.pkl"

model_xgb = joblib.load(MODEL_PATH)
print("Modelo XGBoost carregado com sucesso")
