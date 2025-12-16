def energia_por_bolo(oven_kw, oven_time_hours, rendimento_por_fornada):
    energia_kwh = oven_kw * oven_time_hours
    return energia_kwh / rendimento_por_fornada

def custo_energia_por_bolo(oven_kw, oven_time_hours, rendimento, tarifa_kwh):
    kwh = energia_por_bolo(oven_kw, oven_time_hours, rendimento)
    return kwh * tarifa_kwh

def custo_ingredientes_por_bolo(recipe_ingredients, ingredients):
    merged = recipe_ingredients.merge(ingredients, on="ingredient_id")
    merged["cost"] = merged["quantity"] * merged["cost_per_unit"]
    return merged["cost"].sum()

def custo_total_bolo(ingredientes, energia, mao_obra, overheads, embalagem):
    return ingredientes + energia + mao_obra + overheads + embalagem
