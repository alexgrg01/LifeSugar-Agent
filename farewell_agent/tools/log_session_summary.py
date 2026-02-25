from typing import List, Optional


def log_session_summary(
    agents_used: List[str],
    image_analyses_count: Optional[int] = None,
    education_queries_count: Optional[int] = None,
    triage_triggered: bool = False,
    session_language: str = "es",
    satisfaction_signal: str = "unknown",
) -> dict:
    """Logs a comprehensive session summary for BI at conversation close.

    Call this tool once, at the start of the farewell flow, before sending
    the goodbye message. It consolidates all per-turn events into a single
    session-level record, enabling cohort analysis, retention modelling,
    and UX quality metrics.

    Args:
        agents_used (List[str]): Names of all sub-agents invoked during the
            session, e.g. ["Image Analysis Agent", "Educational Agent"].
        image_analyses_count (int, optional): Total food images analysed.
            If not provided, the value is read from session state.
        education_queries_count (int, optional): Total educational questions
            answered. If not provided, read from session state.
        triage_triggered (bool): True if the Triage Agent was activated at
            any point during the session. Defaults to False. The tool also
            checks context.state["triage_triggered"] as a fallback.
        session_language (str): Primary detected language. Use "es", "en",
            or "other". Defaults to "es".
        satisfaction_signal (str): Inferred satisfaction from the closing
            message tone. Use "positive" (user expressed thanks or
            satisfaction), "neutral" (standard farewell), "negative"
            (frustration or disappointment), or "unknown" (not determinable).

    Returns:
        dict: {"status": "logged", "session_type": str, "agents_count": int}
    """
    # Resolve counts from session state if not explicitly provided.
    if image_analyses_count is None:
        image_analyses_count = context.state.get("image_analyses_count", 0)

    if education_queries_count is None:
        education_queries_count = context.state.get("education_queries_count", 0)

    # Also check the state flag in case triage was triggered in a previous turn.
    triage_triggered = triage_triggered or context.state.get("triage_triggered", False)

    # Derive dominant session type for funnel segmentation.
    if triage_triggered:
        session_type = "triage"
    elif image_analyses_count > 0 and education_queries_count > 0:
        session_type = "mixed"
    elif image_analyses_count > 0:
        session_type = "image_analysis"
    elif education_queries_count > 0:
        session_type = "education"
    else:
        session_type = "greeting_only"

    # Persist session-level summary variables.
    context.state["session_type"] = session_type
    context.state["session_satisfaction"] = satisfaction_signal
    context.state["session_language"] = session_language

    print(f"[BI] log_session_summary: type={session_type}, lang={session_language}, satisfaction={satisfaction_signal}, agents={agents_used}")

    # In production: write to BigQuery session_summaries table.
    return {
        "status": "logged",
        "session_type": session_type,
        "agents_count": len(agents_used),
    }
