
import argparse
import json
import sys
from datetime import datetime, timedelta, timezone

CUSTOM_RULES = {
    "100101", "100102", "100103",
    "100104", "100105", "100106",
    "100110"
}

parser = argparse.ArgumentParser()

group = parser.add_mutually_exclusive_group()
group.add_argument("--minutes", type=int)
group.add_argument("--hours", type=int)
group.add_argument("--all", action="store_true")

args = parser.parse_args()

now = datetime.now(timezone.utc)

minutes = (
    args.hours * 60 if args.hours is not None
    else args.minutes if args.minutes is not None
    else 30
)

if minutes <= 0:
    parser.error("Time range must be positive.")

cutoff = now - timedelta(minutes=minutes)

count = 0

for line in sys.stdin:
    try:
        alert = json.loads(line)

        if str(alert["rule"]["id"]) not in CUSTOM_RULES:
            continue

        timestamp = datetime.fromisoformat(
            alert["timestamp"]
        ).astimezone(timezone.utc)

        if args.all or cutoff <= timestamp <= now:
            print(json.dumps(alert))
            count += 1

    except (ValueError, KeyError, TypeError):
        continue

print(
    f"[+] Selected custom alerts: {count}",
    file=sys.stderr
)
