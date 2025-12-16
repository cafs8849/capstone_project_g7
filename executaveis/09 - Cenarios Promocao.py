from imports import *
import joblib
from pathlib import Path

# --------------------------------------------------
# Paths
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "modelo_xgb.pkl"
OUTPUT_DIR = BASE_DIR / "docs"
OUTPUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# Carregar modelo
# --------------------------------------------------
model = joblib.load(MODEL_PATH)

# --------------------------------------------------
# Criar horizonte futuro (14 dias)
# --------------------------------------------------
start_date = pd.Timestamp.today().normalize()
dates = pd.date_range(start_date, periods=14)

base_context = {
    "rolling_7": 18,
    "rolling_30": 15
}

df_future = pd.DataFrame({
    "date": dates,
    "dayofweek": dates.dayofweek,
    "week": dates.isocalendar().week.astype(int),
    "month": dates.month
})

# --------------------------------------------------
# Cenário SEM promoção
# --------------------------------------------------
df_no_promo = df_future.copy()
df_no_promo["is_promotion"] = 0
df_no_promo["discount_percent"] = 0
df_no_promo["rolling_7"] = base_context["rolling_7"]
df_no_promo["rolling_30"] = base_context["rolling_30"]

df_no_promo["predicted_demand"] = model.predict(
    df_no_promo[
        [
            "dayofweek",
            "week",
            "month",
            "rolling_7",
            "rolling_30",
            "is_promotion",
            "discount_percent",
        ]
    ]
)

# --------------------------------------------------
# Cenário COM promoção
# --------------------------------------------------
df_promo = df_future.copy()
df_promo["is_promotion"] = 1
df_promo["discount_percent"] = 20
UPLIFT_PROMO = 1.3
df_promo["rolling_7"] = base_context["rolling_7"] * UPLIFT_PROMO
df_promo["rolling_30"] = base_context["rolling_30"] * UPLIFT_PROMO

df_promo["predicted_demand"] = model.predict(
    df_promo[
        [
            "dayofweek",
            "week",
            "month",
            "rolling_7",
            "rolling_30",
            "is_promotion",
            "discount_percent",
        ]
    ]
)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))

plt.plot(
    df_no_promo["date"],
    df_no_promo["predicted_demand"],
    label="Sem promoção",
    marker="o"
)

plt.plot(
    df_promo["date"],
    df_promo["predicted_demand"],
    label="Com promoção",
    marker="o"
)

plt.title("Previsão de Demanda: Com vs Sem Promoção")
plt.xlabel("Data")
plt.ylabel("Quantidade prevista de bolos")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "demanda_prevista_promocao.png")
plt.show()
