
from light_status import get_status
from light_controls import (
    enable_auto_reply,
    disable_auto_reply,
    get_auto_reply_status
)


def get_help():
    return (
        "LIGHT AI COMMANDS\n"
        "/help - Show commands\n"
        "/status - Check assistant status\n"
        "/on - Enable auto-reply\n"
        "/off - Disable auto-reply"
    )


def get_bot_status():
    status = get_status()

    return (
        f"Online: {status['online']}\n"
        f"Auto Reply: {get_auto_reply_status()}\n"
        f"Messages: {status['total_messages']}\n"
        f"Replies: {status['total_replies']}"
    )
