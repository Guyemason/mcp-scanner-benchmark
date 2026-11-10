#!/usr/bin/env bash
set -u

TARGET="${1:-http://127.0.0.1:18000/mcp}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
OUTPUT_DIR="$REPO_ROOT/scanner-output/cisco"

mkdir -p "$OUTPUT_DIR"

TIMESTAMP="$(date +'%Y%m%d_%H%M%S')"
OUTPUT_FILE="$OUTPUT_DIR/cisco_${TIMESTAMP}.json"
ERROR_FILE="$OUTPUT_DIR/cisco_${TIMESTAMP}.err"
TIME_FILE="$OUTPUT_DIR/cisco_${TIMESTAMP}.time"

echo "Cisco MCP Scanner"
echo "Target: $TARGET"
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
