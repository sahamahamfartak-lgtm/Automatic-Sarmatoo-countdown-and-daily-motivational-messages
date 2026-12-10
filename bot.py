import os
import requests
import time
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN = os.environ["BALE_BOT_TOKEN"]
CHAT_ID = os.environ["BALE_CHAT_ID"]
START_DATE = os.environ["START_DATE"]

BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

def send_message(text):
    requests.post(
        f"{BASE_URL}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text}
    )

while True:
    today = datetime.now(ZoneInfo("Asia/Tehran")).date()
    start = datetime.strptime(START_DATE, "%Y-%m-%d").date()
    days = max(0, (today - start).days)

    send_message(f"🌟 سرماتو\nروز {days} از آغاز مسیر رو به جلو")

    time.sleep(86400)
