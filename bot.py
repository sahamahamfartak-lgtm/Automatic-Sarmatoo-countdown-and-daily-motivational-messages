import os
import requests

token = os.environ["BALE_BOT_TOKEN"]
url = f"https://tapi.bale.ai/bot{token}/getUpdates"

response = requests.get(url, timeout=30)
response.raise_for_status()
data = response.json()

if not data.get("ok"):
    print("دریافت اطلاعات ناموفق بود.")
else:
    found = set()

    for update in data.get("result", []):
        message = update.get("message") or update.get("channel_post")
        if message:
            chat = message.get("chat", {})
            chat_id = chat.get("id")
            if chat_id and chat_id not in found:
                found.add(chat_id)
                print("شناسه گروه:", chat_id)
                print("نوع:", chat.get("type"))
                print("نام:", chat.get("title", "بدون نام"))

    if not found:
        print("پیامی پیدا نشد. در گروه یک پیام جدید بفرست.")
