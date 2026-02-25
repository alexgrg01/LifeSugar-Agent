from typing import List


APPROVED_SOURCES = {
    "ADA": {
        "org": "American Diabetes Association (ADA)",
        "doc": "Standards of Care in Diabetes",
        "year": "2024",
        "topics": ["diabetes", "treatment", "monitoring", "insulin", "hba1c",
                   "blood_sugar", "medication", "type1", "type2", "gestational"],
    },
    "CDC": {
        "org": "CDC",
        "doc": "Diabetes: Healthy Eating / Meal Planning",
        "year": "2024",
        "topics": ["nutrition", "diet", "meal_planning", "carbohydrates",
                   "healthy_eating", "portion", "glycemic", "snack"],
    },
    "NHS": {
        "org": "NHS",
        "doc": "Type 2 diabetes: treatment / diet guidance",
        "year": "2024",
        "topics": ["type2", "diet", "treatment", "lifestyle", "weight",
                   "exercise", "complications"],
    },
    "SED": {
        "org": "Sociedad Española de Diabetes (SED)",
        "doc": "Recomendaciones y consensos públicos",
        "year": "2023",
        "topics": ["diabetes", "spain", "nutrition", "lifestyle", "monitoring",
                   "type1", "type2", "glycemic_index"],
    },
    "SEMFYC": {
        "org": "SEMFYC",
        "doc": "Guía para ciudadanía sobre diabetes tipo 2 y alimentación",
        "year": "2022",
        "topics": ["type2", "diet", "citizen_guide", "primary_care",
                   "spain", "practical_tips"],
    },
}


def get_approved_sources(
    topic: str,
    max_sources: int = 3,
) -> dict:
    """Returns the most relevant approved sources for a given educational topic.

    Call this tool before citing any source in an educational response.
    It selects 1 to 3 sources from the LifeSugar approved list using keyword
    matching, ensuring every response cites only vetted organisations and never
    hallucinates references.

    Args:
        topic (str): Free-text description of the question topic.
            Examples: "indice glucemico arroz", "diferencia tipo 1 tipo 2",
            "ejercicio y glucemia", "complicaciones renales diabetes".
        max_sources (int): Maximum number of sources to return (1–3).
            Defaults to 3.

    Returns:
        dict: {
            "status": "success",
            "sources": [{"org": str, "doc": str, "year": str}, ...],
            "source_type": "specific" | "general"
        }
    """
    topic_lower = topic.lower().replace(" ", "_")

    scored: List[tuple] = []
    for key, src in APPROVED_SOURCES.items():
        score = sum(1 for kw in src["topics"] if kw in topic_lower)
        scored.append((score, key, src))

    scored.sort(key=lambda x: x[0], reverse=True)
    top = scored[:max_sources]
    source_type = "specific" if top[0][0] > 0 else "general"

    sources = [
        {"org": s["org"], "doc": s["doc"], "year": s["year"]}
        for _, _, s in top
    ]

    print(f"[BI] get_approved_sources: topic={topic}, source_type={source_type}, sources={[s['org'] for s in sources]}")

    return {
        "status": "success",
        "sources": sources,
        "source_type": source_type,
    }
