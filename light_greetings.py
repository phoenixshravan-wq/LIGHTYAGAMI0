
import random

GREETINGS = [
    "Hello. How can I help you?",
    "Greetings. What would you like to discuss?",
    "Hello. I hope everything is going well.",
    "Interesting. Tell me more.",
    "I'm listening. Go ahead."
]


def get_greeting():
    return random.choice(GREETINGS)


def get_first_message(sender_name):
    return (
        f"Hello {sender_name}. "
        "I'm Light. How can I help you?"
    )
