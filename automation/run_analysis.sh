
#!/bin/bash

set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"

mkdir -p results

ALERT_FILE="/var/ossec/logs/alerts/alerts.json"

SNAPSHOT=$(mktemp)
trap 'rm -f "$SNAPSHOT"' EXIT

echo "[+] Collecting and filtering alerts..."

sudo cat "$ALERT_FILE" |
    python3 filter_alerts.py "$@" > "$SNAPSHOT"

echo "[+] Analysing security events..."

python3 alert_analyzer.py < "$SNAPSHOT" \
    > results/alert_summary.txt

python3 attack_timeline.py < "$SNAPSHOT" \
    > results/attack_timeline.csv

python3 ip_enrichment.py \
    > results/ip_enrichment.txt

echo "[+] Generating integrated report..."
echo

python3 report_generator.py |
    tee results/incident_report.md

echo
echo "[+] SOC analysis completed."
