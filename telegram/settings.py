import os
from dotenv import load_dotenv


load_dotenv()

API_ID = os.getenv("TELEGRAM_API_ID")
API_HASH = os.getenv("TELEGRAM_API_HASH")
STRING_SESSION = os.getenv("TELEGRAM_STRING_SESSION")
READ_FOLDER_NAME = os.getenv("TELEGRAM_READ_FOLDER_NAME")
