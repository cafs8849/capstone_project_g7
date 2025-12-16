def recomendacao_basica(sales, month):
    popular = sales.groupby("recipe_id").sum().sort_values("quantity_sold", ascending=False)
    pop = popular.index.tolist()[:5]

    sazonal = sales[sales["date"].str.contains(f"-{month:02d}-")]
    saz_top = sazonal.groupby("recipe_id").sum().sort_values("quantity_sold", ascending=False).index.tolist()[:5]

    return {
        "top_geral": pop,
        "top_sazonal_mes": saz_top
    }
