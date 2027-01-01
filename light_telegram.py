
import os
import asyncio

from telethon import TelegramClient, events
from light_ai import generate_reply

API_ID = int(os.environ["TG_API_ID"])
API_HASH = os.environ["TG_API_HASH"]

client = TelegramClient(
    "light_session",
    API_ID,
    API_HASH
)

AUTO_REPLY_ENABLED = True


@client.on(events.NewMessage(incoming=True))
async def handle_private_message(event):

    global AUTO_REPLY_ENABLED

    if not event.is_private:
        return

    if not AUTO_REPLY_ENABLED:
        return

    if event.sender_id == (await client.get_me()).id:
        return

    message = event.raw_text

    if not message:
        return

    sender = await event.get_sender()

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

    except Exception as error:
        print("Reply error:", error)


async def main():
    print("Light AI is starting...")
    await client.start()
    print("Light AI is online.")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
