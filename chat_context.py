MAX_CONTEXT_MESSAGES = 10


def select_recent_messages(messages: list[dict[str, str]]) -> list[dict[str, str]]:
    return messages[-MAX_CONTEXT_MESSAGES:]
