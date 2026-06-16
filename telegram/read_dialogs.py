import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.functions.messages import GetDialogFiltersRequest, MarkDialogUnreadRequest
from telethon.tl.types import InputDialogPeer
from telegram import settings


async def main() -> None:
    # StringSession позволяет авторизоваться без интерактивного входа
    client = TelegramClient(StringSession(settings.STRING_SESSION), settings.API_ID, settings.API_HASH)
    await client.start()

    # Получаем список папок (фильтров диалогов) из Telegram
    filters = await client(GetDialogFiltersRequest())

    target_filter = None
    for f in filters:
        # DialogFilterDefault (папка "Все чаты") не имеет атрибута title — пропускаем её
        if getattr(f, 'title', None) == settings.READ_FOLDER_NAME:
            target_filter = f
            break

    if target_filter is None:
        print(f"Folder '{settings.READ_FOLDER_NAME}' not found")
        return

    # Загружаем все диалоги, чтобы получить unread_count и заполнить кэш сущностей
    dialogs = await client.get_dialogs()
    dialog_map = {dialog.entity.id: dialog for dialog in dialogs}

    # Папка хранит чаты как список peer-ов: закреплённые + обычные
    peers = list(target_filter.pinned_peers) + list(target_filter.include_peers)

    for peer in peers:
        try:
            entity = await client.get_entity(peer)
            dialog = dialog_map.get(entity.id)
            if dialog is None:
                continue

            # Два вида "непрочитанности":
            # - unread_count > 0: есть реально непрочитанные сообщения
            # - unread_mark: чат помечен непрочитанным вручную (сообщений может не быть)
            has_unread = dialog.unread_count > 0
            has_unread_mark = getattr(dialog.dialog, 'unread_mark', False)

            if not has_unread and not has_unread_mark:
                continue

            if has_unread:
                await client.send_read_acknowledge(entity)
            if has_unread_mark:
                # send_read_acknowledge не снимает ручную метку — нужен отдельный запрос
                input_peer = await client.get_input_entity(entity)
                await client(MarkDialogUnreadRequest(unread=False, peer=InputDialogPeer(peer=input_peer)))

            print(f"Read: {dialog.name}")
        except Exception as exc:
            print(f"Error processing {peer}: {exc}")


if __name__ == "__main__":
    asyncio.run(main())
