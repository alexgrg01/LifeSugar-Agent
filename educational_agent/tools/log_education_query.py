from typing import List, Optional


def log_education_query(
    query_type: str,
    topic_keywords: Optional[List[str]] = None,
    sources_used: Optional[List[str]] = None,
    language: Optional[str] = None,
    medication_request: bool = False,
) -> dict:
    """Logs an educational query for BI content analysis.

    Call this tool after every educational response. Each call produces a
    record in the education_queries BI table, enabling content gap analysis
    (which topics are asked most), medication request frequency tracking,
    source usage analytics, and language segmentation.

    Args:
        query_type (str): Category of the educational question. Use one of:
            "general_diabetes" (diabetes concepts, types, diagnosis),
            "nutrition" (foods, macros, GI, meal planning),
            "lifestyle" (exercise, sleep, stress),
            "monitoring" (HbA1c, glucose, CGM, testing),
            "medication_request" (user asked for dose/medication — rejected),
            "complications" (retinopathy, neuropathy, nephropathy, etc.),
            "other" (anything else within scope).
        topic_keywords (List[str], optional): 2–5 keywords extracted from the
            user's question, e.g. ["índice glucémico", "arroz", "tipo 2"].
        sources_used (List[str], optional): Organisation names cited in the
            response, e.g. ["American Diabetes Association (ADA)", "SED"].
        language (str, optional): Detected language code. Use "es", "en",
            or "other".
        medication_request (bool): Set to True if the user explicitly requested
            a dose or medication adjustment (always rejected by this agent).

    Returns:
        dict: {"status": "logged", "query_type": str}
    """
    # Increment the education query counter for this session.
    current_count = context.state.get("education_queries_count", 0)
    context.state["education_queries_count"] = current_count + 1

    # Track medication requests separately (key safety and product signal).
    if medication_request:
        med_count = context.state.get("medication_requests_count", 0)
        context.state["medication_requests_count"] = med_count + 1

    print(f"[BI] log_education_query: type={query_type}, keywords={topic_keywords}, med_request={medication_request}")

    # In production: write to BigQuery education_queries table.
    return {
        "status": "logged",
        "query_type": query_type,
    }
