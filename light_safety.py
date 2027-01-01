
BLOCKED_PHRASES = [
    "send me your password",
    "share your api key",
    "send your otp",
    "share your login code"
]


def is_safe_message(message):
    if not message:
        return False

    text = message.lower().strip()

    if not text:
        return False

    if len(text) > 4000:
        return False

    for phrase in BLOCKED_PHRASES:
        if phrase in text:
            return False

    return True


def safety_notice():
    return (
        "For your security, never share passwords, "
        "OTPs, API keys, or login codes."
    )
