
import csv
from collections import Counter
from datetime import datetime, timezone

with open("results/attack_timeline.csv") as file:
    events = list(csv.DictReader(file))

def severity(level):
    if level >= 15:
        return "Critical"
    if level >= 12:
        return "High"
    if level >= 7:
        return "Medium"
    return "Low"

rule_counts = Counter(
    event["Rule ID"] for event in events
)

severity_counts = Counter(
    severity(int(event["Level"])) for event in events
)

highest = max(
    (int(event["Level"]) for event in events),
    default=0
)

files = sorted({
    event["File"] for event in events
    if event["File"] not in ("", "N/A")
})

print("# SOC Integrated Analysis Report")
print()
print("## 1. Executive Summary")
print()
print("- Generated:", datetime.now(timezone.utc).isoformat())
print("- Total alerts:", len(events))
print("- Highest level:", highest if events else "N/A")
print("- Severity:", severity(highest) if events else "N/A")
print("- Status:", "Pending analyst review" if events else "No alerts")

if events:
    print("- First event:", events[0]["Timestamp UTC"])
    print("- Last event:", events[-1]["Timestamp UTC"])

print("\n## 2. Severity Distribution\n")

for name in ["Critical", "High", "Medium", "Low"]:
    print(f"- {name}: {severity_counts[name]}")

print("\n## 3. Detection Summary\n")

for rule, count in sorted(rule_counts.items()):
    print(f"- Rule {rule}: {count} alerts")

print("\n## 4. Threat Intelligence\n")

with open("results/ip_enrichment.txt") as file:
    for line in file:
        line = line.strip()
        if line and not line.startswith("==="):
            print("- " + line)

print("\n## 5. Affected Files\n")

for path in files:
    print("- " + path)

if not files:
    print("- No file modifications recorded.")

print("\n## 6. Recent Event Timeline\n")

for event in events[-10:]:
    print(f"- {event['Timestamp UTC']} | "
          f"Level {event['Level']} | "
          f"{event['Description']}")

print("\n## 7. Recommended Investigation\n")

recommendations = {
    "100101": "Verify whether the SSH login was authorised.",
    "100102": "Investigate repeated SSH authentication failures.",
    "100103": "Investigate login success following suspected brute force.",
    "100104": "Review privileged commands and user activity.",
    "100105": "Inspect modified files and compare with trusted versions.",
    "100106": "Review firewall logs and suspected scanning activity.",
    "100110": "Review blocked network connections."
}

for rule in sorted(rule_counts):
    if rule in recommendations:
        print("- " + recommendations[rule])

print("\n## 8. Supporting Evidence\n")

print("- results/alert_summary.txt")
print("- results/attack_timeline.csv")
print("- results/ip_enrichment.txt")
