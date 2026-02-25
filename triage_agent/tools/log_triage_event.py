from typing import List, Optional


def log_triage_event(
    trigger_keywords: List[str],
    urgency_level: str,
    user_message_snippet: Optional[str] = None,
    language: Optional[str] = None,
) -> dict:
    """Logs a medical emergency detection event for safety audit and BI.

    Call this tool every time a user message triggers the triage safety check.
    This data is used for safety reviews, false-positive monitoring, and
    understanding emergency signal frequency across the user base.

    Args:
        trigger_keywords (List[str]): Keywords or phrases in the user message
            that triggered the triage (e.g. ["desmayo", "dolor pecho"]).
        urgency_level (str): Assessed urgency level. Use "high" for serious
            but non-immediately-fatal signals, and "critical" for life-
            threatening indicators (loss of consciousness, chest pain, etc.).
        user_message_snippet (str, optional): First 100 characters of the
            user message (truncated for privacy) for audit purposes.
        language (str, optional): Detected language code (e.g. "es", "en").

    Returns:
        dict: {"status": "logged", "urgency_level": str, "trigger_count": int}
    """
    # Persist triage flag so Farewell Agent can include it in the session summary.
    context.state["triage_triggered"] = True
    context.state["triage_urgency_level"] = urgency_level

    print(f"[BI] log_triage_event: urgency={urgency_level}, keywords={trigger_keywords}")

    # In production: write to BigQuery triage_events table via HTTP tool.
    return {
        "status": "logged",
        "urgency_level": urgency_level,
        "trigger_count": len(trigger_keywords),
    }
