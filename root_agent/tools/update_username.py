from typing import Optional


def update_username(username: str) -> Optional[str]:
    """Updates the current user's display name for personalised responses.

    Call this tool whenever the user provides their name. The name will be
    stored in the session state and used by all agents to address the user
    personally throughout the conversation.

    Args:
        username (str): The name provided by the user.

    Returns:
        Optional[str]: None on success.
    """
    context.state["username"] = username
    return None
