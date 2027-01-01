
# Light Yagami - Private Chat Access Control

ALLOWED_USERS = set()

def is_allowed(user_id):
    return user_id in ALLOWED_USERS


def add_allowed_user(user_id):
    ALLOWED_USERS.add(user_id)


def remove_allowed_user(user_id):
    ALLOWED_USERS.discard(user_id)
