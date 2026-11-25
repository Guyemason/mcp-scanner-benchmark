#!/usr/bin/env bash
set -u

TARGET="${1:-http://127.0.0.1:18000/mcp}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "========================================"
echo "MCP Vendor Scanner Benchmark"
echo "Target: $TARGET"
echo "========================================"
echo

echo "[1/2] Cisco MCP Scanner"
echo "----------------------------------------"

if bash "$SCRIPT_DIR/cisco/run.sh" "$TARGET"; then
    CISCO_STATUS="PASS"
else
    CISCO_STATUS="FAIL"
fi

echo
echo "[2/2] Snyk Agent Scan"
echo "----------------------------------------"

if bash "$SCRIPT_DIR/snyk/run.sh" "$TARGET"; then
    SNYK_STATUS="PASS"
else
    SNYK_STATUS="FAIL"
fi

echo
echo "========================================"
echo "Run Summary"
echo "Cisco: $CISCO_STATUS"
echo "Snyk:  $SNYK_STATUS"
echo "========================================"

if [[ "$CISCO_STATUS" == "FAIL" || "$SNYK_STATUS" == "FAIL" ]]; then
    exit 1
fi
