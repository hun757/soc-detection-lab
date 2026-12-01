import json
import sys
from collections import Counter

SOC_RULES = {
    "100101", "100102", "100103",
    "100104", "100105", "100106",
    "100110"
}

rule_counts = Counter()
severity_counts = Counter()
ip_counts = Counter()


def get_severity(level):
    if level >= 15:
        return "Critical"
    elif level >= 12:
        return "High"
    elif level >= 7:
        return "Medium"
    else:
        return "Low"


for line in sys.stdin:
    try:
        alert = json.loads(line)
    except json.JSONDecodeError:
        continue

    rule = alert.get("rule", {})
    rule_id = str(rule.get("id", ""))

    if rule_id not in SOC_RULES:
        continue

    level = rule.get("level", 0)
    severity = get_severity(level)
    src_ip = alert.get("data", {}).get("srcip")
    file_path = alert.get("syscheck", {}).get("path")

    rule_counts[rule_id] += 1
    severity_counts[severity] += 1

    if src_ip:
        ip_counts[src_ip] += 1

    print("-" * 50)
    print("Timestamp:", alert.get("timestamp"))
    print("Rule ID:", rule_id)
    print("Level:", level)
    print("Severity:", severity)
    print("Description:", rule.get("description"))
    print("Source IP:", src_ip or "N/A")

    if file_path:
        print("Modified File:", file_path)

print("\n=== Rule Summary ===")

for rule_id, count in rule_counts.items():
    print(f"Rule {rule_id}: {count}")

print("\n=== Severity Summary ===")

for severity in ["Critical", "High", "Medium", "Low"]:
    print(f"{severity}: {severity_counts[severity]}")

print("\n=== Source IP Summary ===")

for ip, count in ip_counts.most_common():
    print(f"{ip}: {count} alerts")

print("\nTotal custom alerts:", sum(rule_counts.values()))
