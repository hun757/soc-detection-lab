import json
import sys
import csv
from datetime import datetime, timezone

SOC_RULES = {
    "100101", "100102", "100103",
    "100104", "100105", "100106",
    "100110"
}

events = []

for line in sys.stdin:
    try:
        alert = json.loads(line)
        rule = alert.get("rule", {})
        rule_id = str(rule.get("id", ""))

        if rule_id not in SOC_RULES:
            continue

        timestamp = datetime.fromisoformat(alert["timestamp"])
        timestamp = timestamp.astimezone(timezone.utc)

        events.append((timestamp, alert))

    except (json.JSONDecodeError, KeyError, ValueError):
        continue

events.sort(key=lambda event: event[0])

writer = csv.writer(sys.stdout)

writer.writerow([
    "Timestamp UTC",
    "Rule ID",
    "Level",
    "Source IP",
    "Destination IP",
    "User",
    "File",
    "Description"
])

for timestamp, alert in events:
    rule = alert.get("rule", {})
    data = alert.get("data", {})
    syscheck = alert.get("syscheck", {})

    writer.writerow([
        timestamp.isoformat(timespec="milliseconds"),
        rule.get("id"),
        rule.get("level"),
        data.get("srcip", "N/A"),
        data.get("dstip", "N/A"),
        data.get("dstuser") or data.get("srcuser", "N/A"),
        syscheck.get("path", "N/A"),
        rule.get("description")
    ])
