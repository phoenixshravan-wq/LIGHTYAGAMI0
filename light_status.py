
# Light Yagami - Status Manager

BOT_STATUS = {
    "online": False,
    "auto_reply": False,
    "total_replies": 0,
    "total_messages": 0
}


def set_online(value):
    BOT_STATUS["online"] = value


def enable_auto_reply():
    BOT_STATUS["auto_reply"] = True


def disable_auto_reply():
    BOT_STATUS["auto_reply"] = False


def count_message():
    BOT_STATUS["total_messages"] += 1


def count_reply():
    BOT_STATUS["total_replies"] += 1


def get_status():
    return BOT_STATUS.copy()
