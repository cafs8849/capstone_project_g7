#Importando as bibliotecas
from imports import *

# IMPORTA A FUNÇÃO DE FEATURE ENGINEERING
from feature_engineering import create_features


def create_features(df):
    # Sazonalidade
    df["date"] = pd.to_datetime(df["date"])
    df["dayofweek"] = df["date"].dt.dayofweek
    df["week"] = df["date"].dt.isocalendar().week
    df["month"] = df["date"].dt.month
    df["year"] = df["date"].dt.year
    df["is_weekend"] = df["dayofweek"].isin([5,6]).astype(int)
    #df["is_promotion"] = df.get("is_promotion", 0)
    #df["discount_percent"] = df.get("discount_percent", 0)
    # Tendencia por semana
    df["rolling_7"] = df["quantity_sold"].rolling(7).mean()
    # Tendencia por mês
    df["rolling_30"] = df["quantity_sold"].rolling(30).mean()
    return df
