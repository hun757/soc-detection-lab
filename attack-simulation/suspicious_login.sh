#!/bin/bash

set -euo pipefail

TARGET="192.168.56.10"
TEST_USER="jeonghun"

echo "[+] Scenario: Suspicious SSH Login"
echo "[+] Target: $TARGET"
echo "[+] Username: $TEST_USER"
echo "[+] Expected Rule: 100101 or 100103"

if [[ "${1:-}" != "--run" ]]; then
    echo "[+] Dry run only. No login executed."
    exit 0
fi

ROUTE=$(ip route get "$TARGET")

if [[ "$ROUTE" != *"dev eth1"* || "$ROUTE" != *"src 192.168.56.20"* ]]; then
    echo "[!] Lab network verification failed."
    exit 1
fi

mkdir -p results
TIMESTAMP=$(date -u +%Y%m%d_%H%M%S)

ssh -o PreferredAuthentications=password \
    -o PubkeyAuthentication=no \
    -o NumberOfPasswordPrompts=1 \
    "$TEST_USER@$TARGET" 'whoami; hostname; date -u' \
    2>&1 | tee "results/suspicious_login_$TIMESTAMP.txt"
