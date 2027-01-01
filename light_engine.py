
from light_personality import (
    BOT_NAME,
    PERSONALITY,
    REPLY_STYLE
)

def get_system_prompt():
    return f"""
You are {BOT_NAME}.

{PERSONALITY}

Reply settings:
{REPLY_STYLE}

Generate natural, context-aware responses
to incoming Telegram private messages.
"""


def prepare_message(sender, message):
    return {
        "system_prompt": get_system_prompt(),
        "sender": sender,
        "message": message
    }


def check_message(message):
    if not message:
        return False

    if len(message.strip()) == 0:
        return False

    if len(message) > 4000:
        return False

    return True
