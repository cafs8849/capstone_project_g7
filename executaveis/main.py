# executaveis/main.py
"""
Pipeline principal do projeto:
ETL -> Feature Engineering -> Treinamento -> Salvamento do modelo
Inclui simulação de promoções
"""

from imports import *
from feature_engineering import create_features

# --------------------------------------------------
# Paths
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# 1. ETL - Carga dos dados
# --------------------------------------------------
print("🔄 Carregando dados...")

sales = pd.read_csv(DATA_DIR / "sales.csv")

print("✅ Dados carregados com sucesso")

# --------------------------------------------------
# 2. Simulação de promoções (ESSENCIAL)
# --------------------------------------------------
print("🏷️ Simulando promoções...")

sales["is_promotion"] = 0
sales["discount_percent"] = 0

# 15% dos dias com promoção
promo_idx = sales.sample(frac=0.15, random_state=42).index

sales.loc[promo_idx, "is_promotion"] = 1
sales.loc[promo_idx, "discount_percent"] = 20

# efeito da promoção (regra de negócio)
sales.loc[promo_idx, "quantity_sold"] = (
    sales.loc[promo_idx, "quantity_sold"] * 1.3
).round().astype(int)

print("✅ Promoções simuladas")

# --------------------------------------------------
# 3. Feature Engineering
# --------------------------------------------------
print("🧠 Criando features para previsão...")

df_features = create_features(sales).dropna()

X = df_features[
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

y = df_features["quantity_sold"]

print("✅ Features criadas")

# --------------------------------------------------
# 4. Treinamento do modelo XGBoost
# --------------------------------------------------
print("🚀 Treinando modelo XGBoost...")

model_xgb = xgb.XGBRegressor(
    n_estimators=300,
    learning_rate=0.05,
    random_state=42
)

model_xgb.fit(X, y)

# --------------------------------------------------
# 5. Salvando o modelo (forçando overwrite)
# --------------------------------------------------
model_path = MODEL_DIR / "modelo_xgb.pkl"

if model_path.exists():
    model_path.unlink()  # remove o modelo antigo
    print("♻️ Modelo antigo removido")

joblib.dump(model_xgb, model_path)
print(f"💾 Novo modelo salvo em: {model_path}")

print("🎉 Pipeline executado com sucesso!")
