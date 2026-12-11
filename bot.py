
import asyncio
import re

from telethon import TelegramClient, events, types
from telethon.tl.functions.messages import SendReactionRequest

API_ID =
API_HASH = " "

REACTION = "🍌"

client = TelegramClient("session", API_ID, API_HASH)

# Арч, арча, арчу, арчем, арче, arch, archlinux и т.д.
PATTERN = re.compile(r"(?<!\w)(?:арч|arch)\w*", re.IGNORECASE)


@client.on(events.NewMessage(incoming=True))
async def handler(event):
    message = event.raw_text or ""

    if not PATTERN.search(message):
        return

    try:
        await client(
            SendReactionRequest(
                peer=await event.get_input_chat(),
                msg_id=event.id,
                reaction=[
                    types.ReactionEmoji(emoticon=REACTION)
                ]
            )
        )

        print(f"🍌 Реакция поставлена | chat={event.chat_id} | msg={event.id}")

    except Exception as error:
        print(f"Ошибка реакции: {error}")


async def main():
    await client.start()
    print("🍌 banana-reactor запущен")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
