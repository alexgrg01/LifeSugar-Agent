from typing import Optional


def calculate_portion(
    carbs_per_100g: float,
    protein_per_100g: float,
    fat_per_100g: float,
    kcal_per_100g: float,
    grams: int,
    fiber_per_100g: Optional[float] = 0.0,
    sugars_per_100g: Optional[float] = 0.0,
) -> dict:
    """Calcula los valores nutricionales de una ración a partir de los datos por 100g de Open Food Facts.

    Llama a esta herramienta DESPUÉS de obtener los datos nutricionales por 100g de la
    herramienta open_food_facts. Pásale los valores crudos del campo 'nutriments' y los
    gramos estimados de la porción. Devuelve los rangos definitivos listos para incluir
    en el bloque de salida.

    Args:
        carbs_per_100g (float): Gramos de carbohidratos por 100g (campo: carbohydrates_100g).
        protein_per_100g (float): Gramos de proteínas por 100g (campo: proteins_100g).
        fat_per_100g (float): Gramos de grasas por 100g (campo: fat_100g).
        kcal_per_100g (float): Calorías por 100g (campo: energy-kcal_100g).
        grams (int): Peso estimado de la porción en gramos (estimación visual del agente).
        fiber_per_100g (float, optional): Gramos de fibra por 100g (campo: fiber_100g).
            Útil para ajustar la evaluación del índice glucémico. Default: 0.0.
        sugars_per_100g (float, optional): Gramos de azúcares por 100g (campo: sugars_100g).
            Informativo. Default: 0.0.

    Returns:
        dict: {
            "grams": int,            # porción calculada
            "carbs_min": int,        # carbohidratos mínimos (g)
            "carbs_max": int,        # carbohidratos máximos (g)
            "protein_min": int,      # proteínas mínimas (g)
            "protein_max": int,      # proteínas máximas (g)
            "fat_min": int,          # grasas mínimas (g)
            "fat_max": int,          # grasas máximas (g)
            "calories_min": int,     # calorías mínimas (kcal)
            "calories_max": int,     # calorías máximas (kcal)
            "fiber_g": int,          # fibra para la porción (influye en IG)
            "sugars_g": int,         # azúcares para la porción (informativo)
            "source": "database"     # siempre "database" cuando se llama esta tool
        }
    """
    factor = grams / 100.0

    carbs = round(carbs_per_100g * factor)
    protein = round(protein_per_100g * factor)
    fat = round(fat_per_100g * factor)
    kcal = round(kcal_per_100g * factor)
    fiber = round((fiber_per_100g or 0.0) * factor)
    sugars = round((sugars_per_100g or 0.0) * factor)

    print(f"[HÍBRIDO] calculate_portion: {grams}g → HC:{carbs}g P:{protein}g G:{fat}g {kcal}kcal fibra:{fiber}g")

    # Rango estrecho: ±2g macros y ±10 kcal refleja la incertidumbre de la estimación visual de la porción.
    return {
        "grams": grams,
        "carbs_min": max(0, carbs - 2),
        "carbs_max": carbs + 2,
        "protein_min": max(0, protein - 2),
        "protein_max": protein + 2,
        "fat_min": max(0, fat - 2),
        "fat_max": fat + 2,
        "calories_min": max(0, kcal - 10),
        "calories_max": kcal + 10,
        "fiber_g": fiber,
        "sugars_g": sugars,
        "source": "database",
    }
