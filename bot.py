import os
import random
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN = os.environ["BALE_BOT_TOKEN"]
CHAT_ID = os.environ["BALE_CHAT_ID"]
START_DATE = datetime.strptime(
    os.environ["START_DATE"], "%Y-%m-%d"
).date()

URL = f"https://tapi.bale.ai/bot{TOKEN}/sendMessage"

MESSAGES = [
    "هر قدم کوچک، ما را به موفقیت نزدیک‌تر می‌کند. 🌱",
    "موفقیت نتیجه استمرار، تخصص و تعهد است. 💪",
    "امروز فرصتی تازه برای بهتر شدن است. ☀️",
    "با تلاش و همدلی، آینده را می‌سازیم. 🌟",
    "مسیرهای بزرگ با قدم‌های کوچک آغاز می‌شوند. 🚀"
]

today = datetime.now(ZoneInfo("Asia/Tehran")).date()
days = (today - START_DATE).days + 1

if days < 1:
    print("Countdown has not started yet.")
else:
    message = (
        f"🌟 سرماتو\n"
        f"روز {days} از آغاز مسیر ما\n\n"
        f"{random.choice(MESSAGES)}"
    )

    response = requests.post(
        URL,
        json={"chat_id": CHAT_ID, "text": message},
        timeout=30
    )
    response.raise_for_status()
    print("Message sent successfully.")
