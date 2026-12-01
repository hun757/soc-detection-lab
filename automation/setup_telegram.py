
import json
import os
import re
import secrets
from pathlib import Path
from getpass import getpass
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError

token = getpass("Enter Telegram Bot Token: ").strip()

if not re.fullmatch(r"\d+:[A-Za-z0-9_-]+", token):
    raise SystemExit("Invalid token format.")

BASE_URL = f"https://api.telegram.org/bot{token}"

def api(method, **params):
    try:
        data = urlencode(params).encode()

        with urlopen(
            f"{BASE_URL}/{method}",
            data=data,
            timeout=15
        ) as response:
            result = json.load(response)

        if not result.get("ok"):
            raise SystemExit("Telegram API request failed.")

        return result["result"]

    except HTTPError as error:
        raise SystemExit(f"Telegram HTTP error: {error.code}")

    except (URLError, TimeoutError):
        raise SystemExit("Telegram connection failed.")

bot = api("getMe")
print(f"[+] Connected to @{bot['username']}")

code = "SOC-LAB-" + secrets.token_hex(4)

print(f"Send this message to your bot: {code}")
input("Press Enter after sending the message...")

updates = api("getUpdates")

chat_id = None

for update in updates:
    message = update.get("message", {})
    chat = message.get("chat", {})

    if chat.get("type") == "private" and message.get("text") == code:
        chat_id = chat["id"]
        break

if chat_id is None:
    raise SystemExit("Setup message not found. Try again.")

api(
    "sendMessage",
    chat_id=chat_id,
    text="SOC Lab: Telegram notification test successful."
)

config = Path.home() / ".config/soc-lab/telegram.json"

config.parent.mkdir(
    mode=0o700,
    parents=True,
    exist_ok=True
)

fd = os.open(
    config,
    os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
    0o600
)

os.fchmod(fd, 0o600)

with os.fdopen(fd, "w") as file:
    json.dump({
        "token": token,
        "chat_id": chat_id
    }, file)

print("[+] Telegram configuration saved securely.")
print("[+] Test message sent successfully.")
