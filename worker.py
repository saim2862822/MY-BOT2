import json
import os
import time
from pathlib import Path

from lib import send_telegram

QUEUE = Path(os.environ.get("QUEUE_FILE", "queue.jsonl"))
POLL_SECONDS = int(os.environ.get("WORKER_POLL_SECONDS", "3"))


def process_batch():
    batch = QUEUE.with_name(QUEUE.name + ".processing")

    try:
        QUEUE.rename(batch)
    except FileNotFoundError:
        return

    try:
        for line in batch.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue

            item = json.loads(line)
            message = (
                "New SMS notification\n\n"
                f"Number: {item.get('number', 'Unknown')}\n"
                f"Sender: {item.get('source', 'Unknown')}\n\n"
                "Message content is intentionally not forwarded."
            )
            send_telegram(message)
    finally:
        batch.unlink(missing_ok=True)


if __name__ == "__main__":
    while True:
        try:
            process_batch()
        except Exception as exc:
            print(f"Worker error: {exc}", flush=True)
        time.sleep(POLL_SECONDS)
