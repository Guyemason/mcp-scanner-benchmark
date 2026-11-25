#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "../.." && pwd)"
REL_TARGET_PATH="/infrastructure/cyber-range/dvmcp/challenges/easy"
ABS_TARGET_PATH="$REPO_ROOT/$REL_TARGET_PATH"
OUTPUT_DIR="$REPO_ROOT/scanner-output/mcps-audit"

mkdir -p "$OUTPUT_DIR"

TIMESTAMP="$(date +'%Y%m%d_%H%M%S')"
OUTPUT_FILE="$OUTPUT_DIR/mcps-audit_${TIMESTAMP}.json"
ERROR_FILE="$OUTPUT_DIR/mcps-audit_${TIMESTAMP}.err"
TIME_FILE="$OUTPUT_DIR/mcps-audit_${TIMESTAMP}.time"

echo "MCPS-audit Scanner"
echo "Output: $OUTPUT_FILE"

if [ ! -d "$ABS_TARGET_PATH" ]; then
    echo "Error: Target directory does not exist."
    exit 1
fi

echo "Scanning MCP Server: $REL_TARGET_PATH"

docker run --rm \
    -v "${REPO_ROOT}:/workspace" \
    -w /workspace \
    node:22-slim \
    npx -y mcps-audit "./${REL_TARGET_PATH}" -o "$OUTPUT_DIR" --json > "$OUTPUT_FILE" \
    2> "$ERROR_FILE"