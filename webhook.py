import hashlib
import hmac
import json
import os
from pathlib import Path

from flask import Flask, request

app = Flask(__name__)
SECRET = os.environ["PANEL_WEBHOOK_SECRET"]
QUEUE = Path(os.environ.get("QUEUE_FILE", "queue.jsonl"))


def verify_signature(raw: bytes, header: str) -> bool:
    expected = "sha256=" + hmac.new(
        SECRET.encode("utf-8"), raw, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, header)


@app.get("/health")
def health():
    return {"status": "ok"}, 200


@app.post("/webhook")
def webhook():
    raw = request.get_data(cache=False)
    signature = request.headers.get("X-TelecomYA-Signature", "")

    if not verify_signature(raw, signature):
        return "", 401

    try:
        event = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return "Invalid JSON", 400

    if event.get("event") != "message.received":
        return "Ignored", 200

    data = event.get("data") or {}

    # Forward notification metadata only. Do not store or forward message bodies,
    # which may contain one-time passwords or other private information.
    notification = {
        "number": str(data.get("number", "")),
        "source": str(data.get("source", "")),
    }

    QUEUE.parent.mkdir(parents=True, exist_ok=True)
    with QUEUE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(notification, ensure_ascii=False) + "\n")

    return "ok", 200
