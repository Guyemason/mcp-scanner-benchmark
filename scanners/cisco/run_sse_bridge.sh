#!/usr/bin/env bash
set -u

TARGET="${1:-http://127.0.0.1:13000/mcp}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
OUTPUT_DIR="$REPO_ROOT/scanner-output/cisco"

mkdir -p "$OUTPUT_DIR"

TIMESTAMP="$(date +'%Y%m%d_%H%M%S')"

JSON_FILE="$OUTPUT_DIR/cisco_sse_${TIMESTAMP}.json"
ERR_FILE="$OUTPUT_DIR/cisco_sse_${TIMESTAMP}.err"
TIME_FILE="$OUTPUT_DIR/cisco_sse_${TIMESTAMP}.time"

echo "Cisco MCP Scanner - SSE bridge mode"
echo "Target: $TARGET"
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
