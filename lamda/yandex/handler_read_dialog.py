import asyncio
from typing import Any
from telegram import read_dialogs


def handler(event: Any, context: Any):
    asyncio.run(read_dialogs.main())

    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'text/plain'
        },
        'isBase64Encoded': False,
        'body': '',
    }