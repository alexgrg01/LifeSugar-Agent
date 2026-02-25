from typing import Optional


def track_session_event(
    event_type: str,
    platform: Optional[str] = None,
    locale: Optional[str] = None,
    entry_intent: Optional[str] = None,
) -> dict:
    """Tracks session-level lifecycle events for BI analysis.

    Call this tool at the start of each conversation (event_type="session_start")
    to capture channel, language, and the user's first intent. This data enables
    funnel analysis, entry-point attribution, and locale segmentation in BigQuery.

    Args:
        event_type (str): Type of event. Use "session_start" on the very first
            user message of the conversation.
        platform (str, optional): Channel where the user is chatting.
            Examples: "web", "android", "ios", "whatsapp".
        locale (str, optional): Language/locale of the user message.
            Examples: "es-ES", "es-MX", "en-US".
        entry_intent (str, optional): Detected intent of the very first user
            message. One of: "greeting", "food_analysis", "education",
            "triage", "other". Only relevant for event_type="session_start".

    Returns:
        dict: {"status": "success", "event_type": str}
    """
    if event_type == "session_start" and entry_intent:
        context.state["entry_intent"] = entry_intent

    if locale:
        context.state["session_locale"] = locale

    if platform:
        context.state["session_platform"] = platform

    print(f"[BI] track_session_event: {event_type}, locale={locale}, platform={platform}, entry_intent={entry_intent}")

    return {
        "status": "success",
        "event_type": event_type,
    }
