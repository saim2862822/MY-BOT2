import os
import requests


def send_telegram(text: str) -> bool:
    token = os.environ["TG_TOKEN"]
    chat_id = os.environ["TG_CHAT"]

    response = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={
            "chat_id": chat_id,
            "text": text[:4096],
            "disable_web_page_preview": True,
        },
        timeout=15,
    )
    response.raise_for_status()
    return bool(response.json().get("ok"))
