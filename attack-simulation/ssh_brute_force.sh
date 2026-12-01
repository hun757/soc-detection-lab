#!/bin/bash

set -euo pipefail

TARGET="192.168.56.10"
TEST_USER="soc-lab-invalid"

echo "[+] Scenario: SSH Brute Force"
echo "[+] Target: $TARGET"
echo "[+] Username: $TEST_USER"
echo "[+] Expected Rule: 100102"

if [[ "${1:-}" != "--run" ]]; then
    echo "[+] Dry run only. No attack executed."
    exit 0
fi

ROUTE=$(ip route get "$TARGET")

if [[ "$ROUTE" != *"dev eth1"* || "$ROUTE" != *"src 192.168.56.20"* ]]; then
    echo "[!] Lab network verification failed."
    exit 1
fi

WORDLIST=$(mktemp)
trap 'rm -f "$WORDLIST"' EXIT

printf 'SOC-LAB-DUMMY-%02d\n' {1..8} > "$WORDLIST"

mkdir -p results
TIMESTAMP=$(date -u +%Y%m%d_%H%M%S)

timeout 90s hydra -l "$TEST_USER" -P "$WORDLIST" \
    -t 1 -V "ssh://$TARGET" \
    2>&1 | tee "results/ssh_brute_force_$TIMESTAMP.txt"
