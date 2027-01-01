
import json
import os

MEMORY_FILE = "light_memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4, ensure_ascii=False)


def add_message(chat_id, role, message):
    memory = load_memory()

    chat_id = str(chat_id)

    if chat_id not in memory:
        memory[chat_id] = []

    memory[chat_id].append({
        "role": role,
        "message": message
    })

    memory[chat_id] = memory[chat_id][-20:]

    save_memory(memory)


def get_history(chat_id):
    memory = load_memory()
    return memory.get(str(chat_id), [])
