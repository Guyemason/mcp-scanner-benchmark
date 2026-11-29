#!/usr/bin/env bash
set -u

TARGET="${1:-http://127.0.0.1:18000/mcp}"
TEST_ID="${2:-UNLABELED}"
RUN_NUMBER="${3:-1}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

RAW_DIR="$REPO_ROOT/scanner-output/cisco/raw"
LOG_DIR="$REPO_ROOT/scanner-output/cisco/logs"

mkdir -p "$RAW_DIR" "$LOG_DIR"

SAFE_TEST_ID="$(echo "$TEST_ID" | tr '[:upper:]' '[:lower:]' | tr -d '-')"

OUTPUT_FILE="$RAW_DIR/cisco_${SAFE_TEST_ID}_run${RUN_NUMBER}_raw.json"
ERROR_FILE="$LOG_DIR/cisco_${SAFE_TEST_ID}_run${RUN_NUMBER}.err"
TIME_FILE="$LOG_DIR/cisco_${SAFE_TEST_ID}_run${RUN_NUMBER}.time"

echo "Cisco MCP Scanner"
echo "Test ID: $TEST_ID"
echo "Target: $TARGET"
echo "Run: $RUN_NUMBER"
echo "Output: $OUTPUT_FILE"

if ! command -v mcp-scanner >/dev/null 2>&1; then
    echo "ERROR: mcp-scanner is not installed or not in PATH."
    exit 1
fi

echo -n "Scanner version: "
mcp-scanner --version 2>/dev/null || echo "version unavailable"

echo
echo "Running scan..."

if /usr/bin/time \
    -f "elapsed_seconds=%e" \
    -o "$TIME_FILE" \
    mcp-scanner \
        --analyzers yara \
        --format raw \
        remote \
        --server-url "$TARGET" \
        > "$OUTPUT_FILE" \
        2> "$ERROR_FILE"
then
    echo "Cisco scan completed successfully."
    cat "$TIME_FILE"
    echo "Raw output: $OUTPUT_FILE"

    if [[ -s "$ERROR_FILE" ]]; then
        echo "Scanner also produced stderr output:"
        cat "$ERROR_FILE"
    fi
else
    STATUS=$?
    echo "Cisco scan failed with exit code $STATUS."
    echo "Error output:"
    cat "$ERROR_FILE"
    exit "$STATUS"
fi
