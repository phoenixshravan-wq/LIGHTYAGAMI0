
AUTO_REPLY_ENABLED = False


def enable_auto_reply():
    global AUTO_REPLY_ENABLED
    AUTO_REPLY_ENABLED = True
    return "Light AI auto-reply enabled."


def disable_auto_reply():
    global AUTO_REPLY_ENABLED
    AUTO_REPLY_ENABLED = False
    return "Light AI auto-reply disabled."


def get_auto_reply_status():
    return AUTO_REPLY_ENABLED
