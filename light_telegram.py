
import asyncio
import os

from telethon import TelegramClient, events

from light_ai import generate_reply
from light_access import is_allowed
from light_protection import can_reply
from light_status import (
    set_online,
    count_message,
    count_reply
)
from light_config import (
    TG_API_ID,
    TG_API_HASH,
    AUTO_REPLY,
    MAX_MESSAGE_LENGTH
)

if not TG_API_ID or not TG_API_HASH:
    raise RuntimeError("Telegram API credentials are missing.")

client = TelegramClient(
    "light_session",
    int(TG_API_ID),
    TG_API_HASH
)

AUTO_REPLY_ENABLED = AUTO_REPLY
MY_USER_ID = None


@client.on(events.NewMessage(incoming=True))
async def handle_private_message(event):

    if not event.is_private:
        return

    if event.out:
        return

    if not AUTO_REPLY_ENABLED:
        return

    if not is_allowed(event.sender_id):
        return

    message = event.raw_text or ""

    if not message.strip():
        return

    if len(message) > MAX_MESSAGE_LENGTH:
        return

    if not can_reply(event.chat_id):
        return

    count_message()

    sender = await event.get_sender()

    if getattr(sender, "bot", False):
        return

    sender_name = (
        getattr(sender, "first_name", None)
        or "Unknown"
    )

    try:
        reply = await asyncio.to_thread(
            generate_reply,
            event.chat_id,
            sender_name,
            message
        )

        if reply:
            await event.reply(reply)
            count_reply()

    except Exception as error:
        print("Reply error:", error)


async def main():

    global MY_USER_ID

    print("Starting Light AI...")

    await client.start()

    me = await client.get_me()
    MY_USER_ID = me.id

    set_online(True)

    print("Light AI is connected.")
    print("Only approved users can receive replies.")

    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
