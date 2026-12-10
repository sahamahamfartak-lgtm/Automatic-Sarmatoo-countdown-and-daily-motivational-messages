import os
import time
import random
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN = os.environ["BALE_BOT_TOKEN"]
START_DATE = os.environ["START_DATE"]

BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"
TEHRAN = ZoneInfo("Asia/Tehran")

QUOTES = [
    "هر قدم کوچک، ما را به موفقیت نزدیک‌تر می‌کند. 🌱",
    "موفقیت نتیجه استمرار، تخصص و تعهد است. 💪",
    "امروز فرصتی تازه برای بهتر شدن است. ☀️",
    "با تلاش و همدلی، آینده را می‌سازیم. 🌟",
    "مسیرهای بزرگ با قدم‌های کوچک آغاز می‌شوند. 🚀"
]

def send_message(chat_id, text):
    url = f"{BASE_URL}/sendMessage"
    response = requests.post(
        url,
        json={"chat_id": chat_id, "text": text},
        timeout=30
    )
    response.raise_for_status()
    return response.json()

def get_updates(offset=None):
    params = {"timeout": 30}
    if offset is not None:
        params["offset"] = offset

    response = requests.get(
        f"{BASE_URL}/getUpdates",
        params=params,
        timeout=40
    )
    response.raise_for_status()
    return response.json()

def main():
    offset = None
    group_id = None
    last_sent = None

    if os.path.exists("group_id.txt"):
        with open("group_id.txt", "r") as f:
            group_id = f.read().strip()

    if os.path.exists("last_sent.txt"):
        with open("last_sent.txt", "r") as f:
            last_sent = f.read().strip()

    start_date = datetime.strptime(
        START_DATE, "%Y-%m-%d"
    ).date()

    print("Sarmatoo bot started")

    while True:
        try:
            data = get_updates(offset)

            for update in data.get("result", []):
                offset = update["update_id"] + 1

                message = update.get("message", {})
                chat = message.get("chat", {})
                chat_type = chat.get("type")

                if chat_type in ("group", "supergroup"):
                    group_id = str(chat["id"])

                    with open("group_id.txt", "w") as f:
                        f.write(group_id)

                    text = message.get("text", "")
                    if text.startswith("/start"):
                        send_message(
                            group_id,
                            "سلام! ربات سرماتو آماده دریافت پیام است. 🌟"
                        )

            now = datetime.now(TEHRAN)
            today = now.date()
            today_text = today.isoformat()

            if (
                group_id
                and today >= start_date
                and now.hour == 0
                and last_sent != today_text
            ):
                days = (today - start_date).days + 1

                message = (
                    f"🌟 سرماتو\n"
                    f"روز {days} از آغاز مسیر ما\n\n"
                    f"{random.choice(QUOTES)}"
                )

                send_message(group_id, message)

                with open("last_sent.txt", "w") as f:
                    f.write(today_text)

                last_sent = today_text

        except Exception as error:
            print("Error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
