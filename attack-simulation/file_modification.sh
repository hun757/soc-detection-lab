#!/bin/bash

set -euo pipefail

TARGET="192.168.56.10"
TEST_USER="jeonghun"
TARGET_FILE="/opt/soc-lab/critical.conf"

echo "[+] Scenario: Critical File Modification"
echo "[+] Target: $TARGET"
echo "[+] File: $TARGET_FILE"
echo "[+] Expected Rule: 100105"

if [[ "${1:-}" != "--run" ]]; then
    echo "[+] Dry run only. No file modified."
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
    "test -f '$TARGET_FILE' && echo '# SOC lab modification $TIMESTAMP' | sudo tee -a '$TARGET_FILE'" \
    2>&1 | tee "results/file_modification_$TIMESTAMP.txt"
