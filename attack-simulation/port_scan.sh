#!/bin/bash

set -euo pipefail

TARGET="192.168.56.10"
PORTS="8000-8019"

echo "[+] Scenario: Port Scanning"
echo "[+] Target: $TARGET"
echo "[+] Ports: $PORTS"
echo "[+] Expected Rule: 100106"

if [[ "${1:-}" != "--run" ]]; then
    echo "[+] Dry run only. No scan executed."
    exit 0
fi

ROUTE=$(ip route get "$TARGET")

if [[ "$ROUTE" != *"dev eth1"* || "$ROUTE" != *"src 192.168.56.20"* ]]; then
    echo "[!] Lab network verification failed."
    exit 1
fi

mkdir -p results
TIMESTAMP=$(date -u +%Y%m%d_%H%M%S)

nmap -sT -Pn -n -p "$PORTS" \
    --max-rate 5 --max-retries 0 \
    --host-timeout 30s \
    "$TARGET" -oN "results/port_scan_$TIMESTAMP.txt"
