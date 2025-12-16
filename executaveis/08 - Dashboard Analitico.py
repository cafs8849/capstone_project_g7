from imports import *
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------------
# Paths
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "docs"
OUTPUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# Limpa gráficos antigos
# --------------------------------------------------
for file in OUTPUT_DIR.glob("*.png"):
    file.unlink()
print("🧹 Gráficos antigos removidos")

sns.set_theme(style="whitegrid")

# --------------------------------------------------
# Carga de dados
# --------------------------------------------------
sales = pd.read_csv(DATA_DIR / "sales.csv", parse_dates=["date"])
recipes = pd.read_csv(DATA_DIR / "recipes.csv")

# --------------------------------------------------
# Parâmetros financeiros (exemplo)
# --------------------------------------------------
PRECO_VENDA = 50.0      # R$ por bolo
CUSTO_UNITARIO = 30.0   # R$ por bolo

# --------------------------------------------------
# Base analítica
# --------------------------------------------------
df = (
    sales.merge(recipes, on="recipe_id")
    .sort_values("date")
)

df["receita"] = df["quantity_sold"] * PRECO_VENDA
df["custo"] = df["quantity_sold"] * CUSTO_UNITARIO
df["lucro"] = df["receita"] - df["custo"]

# --------------------------------------------------
# 1️⃣ Lucro diário
# --------------------------------------------------
lucro_dia = df.groupby("date")[["receita", "custo", "lucro"]].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(lucro_dia["date"], lucro_dia["lucro"])
plt.title("Lucro Diário")
plt.xlabel("Data")
plt.ylabel("Lucro (R$)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "lucro_diario.png")
plt.close()

# --------------------------------------------------
# 2️⃣ Lucro semanal
# --------------------------------------------------
df["week"] = df["date"].dt.to_period("W").astype(str)

lucro_semana = df.groupby("week")[["receita", "custo", "lucro"]].sum().reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(data=lucro_semana, x="week", y="lucro")
plt.title("Lucro por Semana")
plt.xlabel("Semana")
plt.ylabel("Lucro (R$)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "lucro_semanal.png")
plt.close()

# --------------------------------------------------
# 3️⃣ Lucro acumulado em 6 meses
# --------------------------------------------------
lucro_dia["lucro_acumulado"] = lucro_dia["lucro"].cumsum()

plt.figure(figsize=(10, 5))
plt.plot(lucro_dia["date"], lucro_dia["lucro_acumulado"])
plt.title("Lucro Acumulado (6 meses)")
plt.xlabel("Data")
plt.ylabel("Lucro acumulado (R$)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "lucro_acumulado_6_meses.png")
plt.close()

# --------------------------------------------------
# 4️⃣ Custo diário
# --------------------------------------------------
plt.figure(figsize=(10, 5))
plt.plot(lucro_dia["date"], lucro_dia["custo"])
plt.title("Custo Diário")
plt.xlabel("Data")
plt.ylabel("Custo (R$)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "custo_diario.png")
plt.close()

# --------------------------------------------------
# 5️⃣ Custo semanal
# --------------------------------------------------
plt.figure(figsize=(10, 5))
sns.barplot(data=lucro_semana, x="week", y="custo")
plt.title("Custo por Semana")
plt.xlabel("Semana")
plt.ylabel("Custo (R$)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "custo_semanal.png")
plt.close()

# --------------------------------------------------
# 6️⃣ Custo acumulado em 6 meses
# --------------------------------------------------
lucro_dia["custo_acumulado"] = lucro_dia["custo"].cumsum()

plt.figure(figsize=(10, 5))
plt.plot(lucro_dia["date"], lucro_dia["custo_acumulado"])
plt.title("Custo Acumulado (6 meses)")
plt.xlabel("Data")
plt.ylabel("Custo acumulado (R$)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "custo_acumulado_6_meses.png")
plt.close()

print("📊 Dashboard analítico avançado gerado com sucesso!")
