import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
DEFAULT_SUBJECT = os.getenv("DEFAULT_SUBJECT", "fizika").strip()
DEFAULT_QUIZ_SIZE = int(os.getenv("DEFAULT_QUIZ_SIZE", "10"))

_teacher_raw = os.getenv("TEACHER_IDS", "").strip()
TEACHER_IDS: set[int] = set()
if _teacher_raw:
    for x in _teacher_raw.split(","):
        x = x.strip()
        if x.isdigit():
            TEACHER_IDS.add(int(x))
