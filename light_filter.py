
def should_ignore_message(message):
    if not message:
        return True

    message = message.strip()

    if not message:
        return True

    if len(message) > 4000:
        return True

    return False


def clean_message(message):
    if not message:
        return ""

    return message.strip()
