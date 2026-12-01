from chat_context import MAX_CONTEXT_MESSAGES, select_recent_messages


def test_select_recent_messages_keeps_only_the_most_recent_context():
    messages = [
        {"role": "user", "content": f"message {index}"}
        for index in range(MAX_CONTEXT_MESSAGES + 3)
    ]

    recent_messages = select_recent_messages(messages)

    assert len(recent_messages) == MAX_CONTEXT_MESSAGES
    assert recent_messages[0] == messages[3]
    assert recent_messages[-1] == messages[-1]
    assert len(messages) == MAX_CONTEXT_MESSAGES + 3
