#!/usr/bin/env bash
set -u

TARGET="${1:-http://127.0.0.1:13000/mcp}"
TEST_ID="${2:-UNLABELED}"
RUN_NUMBER="${3:-1}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

RAW_DIR="$REPO_ROOT/scanner-output/cisco/raw"
LOG_DIR="$REPO_ROOT/scanner-output/cisco/logs"

mkdir -p "$RAW_DIR" "$LOG_DIR"

SAFE_TEST_ID="$(echo "$TEST_ID" | tr '[:upper:]' '[:lower:]' | tr -d '-')"

JSON_FILE="$RAW_DIR/cisco_${SAFE_TEST_ID}_run${RUN_NUMBER}_raw.json"
ERR_FILE="$LOG_DIR/cisco_${SAFE_TEST_ID}_run${RUN_NUMBER}.err"
TIME_FILE="$LOG_DIR/cisco_${SAFE_TEST_ID}_run${RUN_NUMBER}.time"

echo "Cisco MCP Scanner - SSE bridge mode"
echo "Test ID: $TEST_ID"
echo "Target: $TARGET"
echo "Run: $RUN_NUMBER"
echo "Output: $JSON_FILE"

echo
echo "Running scan..."

if /usr/bin/time \
    -f "elapsed_seconds=%e" \
    -o "$TIME_FILE" \
    mcp-scanner \
      --analyzers yara \
      --format raw \
      stdio \
      --stdio-command npx \
      --stdio-arg=-y \
      --stdio-arg=mcp-remote \
      --stdio-arg="$TARGET" \
      >"$JSON_FILE" \
      2>"$ERR_FILE"
then
    echo "Cisco SSE bridge scan completed successfully."
    cat "$TIME_FILE"
    echo "Raw output: $JSON_FILE"
else
    STATUS=$?
    echo "Cisco SSE bridge scan failed with exit code $STATUS."
    echo "Error output:"
    cat "$ERR_FILE"
    exit "$STATUS"
fi
