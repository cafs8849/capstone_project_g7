# Importa as bibliotecas
from imports import *

# caminho base do projeto (pasta acima de 'executaveis')
BASE_DIR = Path(__file__).resolve().parent.parent

recipes = pd.read_csv(BASE_DIR / "recipes.csv")
ingredients = pd.read_csv(BASE_DIR / "ingredients.csv")
recipe_ingredients = pd.read_csv(BASE_DIR / "recipe_ingredients.csv")
sales = pd.read_csv(BASE_DIR / "sales.csv")
tariffs = pd.read_csv(BASE_DIR / "electricity_tariff.csv")
overheads = pd.read_csv(BASE_DIR / "overheads.csv")

