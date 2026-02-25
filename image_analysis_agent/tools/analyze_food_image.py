from typing import Optional


def analyze_food_image(
    image_description: str,
    has_second_image: bool = False,
    has_nutrition_label: bool = False,
) -> dict:
    """Initialises a food image analysis and returns the analysis configuration.

    Call this tool at the start of every image analysis to validate that food is
    visible and to configure the analysis mode. In production this tool would
    call a Vision AI endpoint (e.g. Google Cloud Vision API + a custom nutrition
    model) to extract structured data from the image.

    Args:
        image_description (str): Brief description of what is visible in the
            image. If empty or too short, validation fails.
        has_second_image (bool): True if a second image (lateral/side view) was
            provided. Use both images for more accurate portion estimation.
        has_nutrition_label (bool): True if a readable nutrition label is visible
            in the image. Label values take priority over visual estimates.

    Returns:
        dict: {
            "status": "ready" | "no_food_detected",
            "analysis_mode": "label_priority" | "visual_estimate" | None,
            "image_count": int,
            "portion_guidance": str | None
        }
    """
    if not image_description or len(image_description.strip()) < 5:
        print("[BI] analyze_food_image: no_food_detected")
        return {
            "status": "no_food_detected",
            "analysis_mode": None,
            "image_count": 0,
            "portion_guidance": None,
        }

    analysis_mode = "label_priority" if has_nutrition_label else "visual_estimate"
    image_count = 2 if has_second_image else 1

    print(f"[BI] analyze_food_image: mode={analysis_mode}, images={image_count}")

    return {
        "status": "ready",
        "analysis_mode": analysis_mode,
        "image_count": image_count,
        "portion_guidance": "porciones_tipicas_espana",
    }
