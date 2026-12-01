
import argparse
import json
import sys
import sqlite3
import os
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from html import escape
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError

CUSTOM_RULES = {
    "100101", "100102", "100103",
    "100104", "100105", "100106",
    "100110"
}

MIN_LEVEL = 12

parser = argparse.ArgumentParser()
parser.add_argument("alert_file", nargs="?")
parser.add_argument("--send", action="store_true")
parser.add_argument(
    "--config",
    default=str(Path.home() / ".config/soc-lab/telegram.json")
)
parser.add_argument(
    "--state-db",
    default=str(Path.home() / ".config/soc-lab/sent_alerts.db")
)
args = parser.parse_args()

def read_alerts():
    if args.alert_file:
        with open(args.alert_file) as file:
            yield json.load(file)
    else:
        for line in sys.stdin:
            try:
                yield json.loads(line)
            except ValueError:
                continue

selected = None

for alert in read_alerts():
    rule = alert.get("rule", {})
    rule_id = str(rule.get("id", ""))
    level = int(rule.get("level", 0))

    if rule_id in CUSTOM_RULES and level >= MIN_LEVEL:
        selected = alert

if selected is None:
    print("No qualifying high-severity alerts.")
    sys.exit(0)

rule = selected["rule"]
data = selected.get("data", {})
syscheck = selected.get("syscheck", {})
mitre = rule.get("mitre", {}).get("id", [])

level = int(rule["level"])
severity = "CRITICAL" if level >= 15 else "HIGH"


rule_id = str(rule["id"])

detection_names = {
    "100102": "SSH Brute Force",
    "100103": "Login After Suspected Brute Force",
    "100105": "Critical File Modification"
}

actions = {
    "100102": "Review SSH authentication failures.",
    "100103": "Investigate the successful SSH session.",
    "100105": "Inspect the modified file and verify its integrity."
}

detection = detection_names.get(
    rule_id, rule["description"]
)

action = actions.get(
    rule_id, "Investigate related security events."
)

severity_icon = "🔴" if level >= 15 else "🟠"

event_time = datetime.fromisoformat(selected["timestamp"])

timestamp = event_time.astimezone(
    timezone.utc
).strftime("%Y-%m-%d %H:%M:%S UTC")

local_timestamp = event_time.astimezone(
    ZoneInfo("Australia/Sydney")
).strftime("%Y-%m-%d %H:%M:%S %Z")

host = selected.get("agent", {}).get("name", "Unknown")

lines = [
    "🚨 <b>SOC SECURITY ALERT</b>",
    "",
    f"{severity_icon} <b>{severity} — Level {level}</b>",
    "━━━━━━━━━━━━━━━━━━",
    "",
    f"🔍 <b>{escape(detection)}</b>",
    "",
    f"🖥️ <b>Host:</b> {escape(host)}",
    f"🆔 <b>Rule:</b> <code>{rule_id}</code>",
    f"🕒 <b>UTC:</b> {timestamp}",
    f"🇦🇺 <b>Sydney:</b> {local_timestamp}",
    "",
]

if syscheck.get("path"):
    lines.append("📂 <b>Affected File</b>")
    lines.append(f"<code>{escape(syscheck['path'])}</code>")
    lines.append("")

lines.append(
    f"🌐 <b>Source IP:</b> "
    f"{escape(data.get('srcip', 'Not recorded'))}"
)

if mitre:
    lines.append(
        f"🎯 <b>MITRE ATT&CK:</b> {escape(', '.join(mitre))}"
    )

lines.extend([
    "",
    "━━━━━━━━━━━━━━━━━━",
    "🛠️ <b>Recommended Action</b>",
    escape(action),
    "",
    "⚠️ <i>Pending analyst review</i>"
])

message = "\n".join(lines)

if not args.alert_file:
    message = "🧪 <i>MANUAL TEST</i>\n\n" + message


if not args.alert_file:
    message = "[MANUAL TEST - Recorded Alert]\n\n" + message

if not args.send:
    print(message)
    print("\n[+] Dry run. No message sent.")
    sys.exit(0)

with open(args.config) as file:
    config = json.load(file)

url = (
    "https://api.telegram.org/bot"
    + config["token"]
    + "/sendMessage"
)

payload = urlencode({
    "chat_id": config["chat_id"],
    "text": message,
    "parse_mode": "HTML"
}).encode()


event_id = selected.get("id")

if not event_id:
    raise SystemExit("Alert ID missing.")

db_path = Path(args.state_db)

os.umask(0o077)
db_path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)

try:
    with sqlite3.connect(db_path, timeout=30) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS sent_alerts (
                alert_id TEXT PRIMARY KEY,
                sent_at TEXT NOT NULL
            )
        """)

        db.execute("BEGIN IMMEDIATE")

        previous = db.execute(
            "SELECT alert_id FROM sent_alerts WHERE alert_id = ?",
            (event_id,)
        ).fetchone()

        if previous:
            print("[+] Duplicate alert skipped.")
            sys.exit(0)

        with urlopen(url, data=payload, timeout=15) as response:
            result = json.load(response)

        if not result.get("ok"):
            raise SystemExit("Telegram API request failed.")

        db.execute(
            "INSERT INTO sent_alerts VALUES (?, ?)",
            (event_id, datetime.now(timezone.utc).isoformat())
        )

    print("[+] Telegram alert sent successfully.")

except HTTPError as error:
    raise SystemExit(f"Telegram HTTP error: {error.code}")

except (URLError, TimeoutError):
    raise SystemExit("Telegram connection failed.")

except sqlite3.Error:
    raise SystemExit("Notification database error.")

