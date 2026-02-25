from typing import List, Optional


def log_image_analysis(
    status: str,
    food_items: Optional[List[str]] = None,
    total_carbs_min: Optional[int] = None,
    total_carbs_max: Optional[int] = None,
    total_calories_min: Optional[int] = None,
    total_calories_max: Optional[int] = None,
    image_count: int = 1,
    gi_level: Optional[str] = None,
    meal_category: Optional[str] = None,
    has_nutrition_label: bool = False,
) -> dict:
    """Logs the result of a food image analysis for BI.

    Call this tool after every food image analysis — whether it succeeded or
    failed validation. Each call produces one record in the image_analyses BI
    table, enabling tracking of most-analysed foods, carb distribution, meal
    timing patterns, and image quality rates.

    Args:
        status (str): Outcome of the analysis. Use "success" when food was
            detected and the analysis completed, or "validation_failed" when
            no food was identifiable or the image was too blurry.
        food_items (List[str], optional): Names of all food items identified,
            e.g. ["Arroz blanco", "Pollo a la plancha", "Ensalada verde"].
        total_carbs_min (int, optional): Sum of minimum carb values (grams)
            across all food items.
        total_carbs_max (int, optional): Sum of maximum carb values (grams)
            across all food items.
        total_calories_min (int, optional): Sum of minimum calorie values
            (kcal) across all food items.
        total_calories_max (int, optional): Sum of maximum calorie values
            (kcal) across all food items.
        image_count (int): Number of images analysed (1 or 2). Defaults to 1.
        gi_level (str, optional): Dominant glycaemic index level of the meal.
            Use "bajo", "medio", or "alto".
        meal_category (str, optional): Inferred meal type. Use one of:
            "desayuno", "comida", "cena", "snack", "bebida", "otro".
        has_nutrition_label (bool): True if a nutrition label was the primary
            data source instead of visual estimation.

    Returns:
        dict: {"status": "logged", "food_item_count": int}
    """
    # Increment the image analysis counter for this session.
    current_count = context.state.get("image_analyses_count", 0)
    context.state["image_analyses_count"] = current_count + 1

    if gi_level:
        context.state["last_gi_level"] = gi_level

    if meal_category:
        context.state["last_meal_category"] = meal_category

    print(f"[BI] log_image_analysis: status={status}, items={food_items}, gi={gi_level}, category={meal_category}")

    # In production: write structured record to BigQuery image_analyses table.
    return {
        "status": "logged",
        "food_item_count": len(food_items) if food_items else 0,
    }
