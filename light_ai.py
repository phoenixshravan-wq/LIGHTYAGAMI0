
import os
from openai import OpenAI

from light_engine import get_system_prompt
from light_memory import add_message, get_history


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY")
)


def generate_reply(chat_id, sender, message):

    if not client.api_key:
        raise RuntimeError("OPENAI_API_KEY is missing")

    add_message(chat_id, "user", message)

    history = get_history(chat_id)

    messages = [
        {
            "role": "system",
            "content": get_system_prompt()
        }
    ]

    for item in history:
        messages.append({
            "role": item["role"],
            "content": item["message"]
        })

    response = client.chat.completions.create(
        model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        messages=messages
    )

    reply = response.choices[0].message.content

    add_message(chat_id, "assistant", reply)

    return reply
