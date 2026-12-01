#!/bin/bash

set -euo pipefail

TARGET="192.168.56.10"
TEST_USER="jeonghun"

echo "[+] Scenario: Privilege Escalation"
echo "[+] Target: $TARGET"
echo "[+] Expected Rule: 100104"

if [[ "${1:-}" != "--run" ]]; then
    echo "[+] Dry run only. No command executed."
    exit 0
fi

ROUTE=$(ip route get "$TARGET")

if [[ "$ROUTE" != *"dev eth1"* || "$ROUTE" != *"src 192.168.56.20"* ]]; then
    echo "[!] Lab network verification failed."
    exit 1
fi

mkdir -p results
TIMESTAMP=$(date -u +%Y%m%d_%H%M%S)

ssh -tt "$TEST_USER@$TARGET" \
    "sudo /usr/bin/bash -c 'id'" \
    2>&1 | tee "results/privilege_escalation_$TIMESTAMP.txt"
