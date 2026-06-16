# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Python-проект для автоматической пометки диалогов Telegram как прочитанных через Telethon (неофициальный Telegram API). Поддерживает запуск локально и в виде функции Yandex Cloud Functions.

## Setup

```shell
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.template .env  # заполнить значениями
```

Переменные окружения (`.env`):
- `TELEGRAM_API_ID` / `TELEGRAM_API_HASH` — получить на https://my.telegram.org:
  1. Войти через номер телефона
  2. Перейти в **API development tools**
  3. Создать приложение (название и платформа — произвольные)
  4. Скопировать `App api_id` → `TELEGRAM_API_ID` и `App api_hash` → `TELEGRAM_API_HASH`
- `TELEGRAM_STRING_SESSION` — строковая сессия Telethon (генерируется через `telegram/auth.py`)
- `TELEGRAM_READ_FOLDER_NAME` — имя папки Telegram, все чаты в которой нужно пометить прочитанными

## Commands

```shell
make read-dialogs      # пометить диалоги в папке TELEGRAM_READ_FOLDER_NAME как прочитанные

make package-yandex  # собрать zip-архив для деплоя в Yandex Cloud
```

Получить строковую сессию (StringSession) для `TELEGRAM_STRING_SESSION`:
```shell
PYTHONPATH=. python telegram/auth.py
```

## Architecture

```
telegram/
  settings.py       — загружает все переменные окружения; единственный источник конфигурации
  auth.py           — генерирует StringSession (запускается один раз вручную)
  read_dialogs.py   — основная логика: помечает диалоги как прочитанные через StringSession

lamda/yandex/
  handler_read_dialog.py  — обёртка для Yandex Cloud Functions, вызывает read_dialogs.main()
```

При деплое в Yandex Cloud Functions в архив включаются только `lamda/yandex/handler_read_dialog.py`, `telegram/read_dialogs.py`, `telegram/settings.py` и `requirements.txt`.

## Deploy to Yandex Cloud Functions

1. Собрать архив: `make package-yandex` → создаётся `telegram_read_dialogs.zip`
2. Открыть функцию в [консоли Yandex Cloud](https://console.yandex.cloud/) → **Редактировать**
3. Метод редактирования: **Zip-архив** → загрузить `telegram_read_dialogs.zip`
4. Точка входа: `handler_read_dialog.handler`
5. Runtime: `python312` (или актуальная версия Python 3.12)
6. Переменные окружения задать в разделе **Переменные окружения**:
   - `TELEGRAM_API_ID`
   - `TELEGRAM_API_HASH`
   - `TELEGRAM_STRING_SESSION`
   - `TELEGRAM_READ_FOLDER_NAME`
