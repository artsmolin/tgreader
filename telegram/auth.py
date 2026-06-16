import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession

import settings

async def main():
    async with TelegramClient(StringSession(), settings.API_ID, settings.API_HASH) as client:
        print("Session:")
        print(client.session.save())

asyncio.run(main())