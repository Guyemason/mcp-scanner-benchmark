#!/usr/bin/env bash
set -euo pipefail


SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "../.." && pwd)"
REL_TARGET_PATH="/infrastructure/cyber-range/dvmcp/challenges/easy"
ABS_TARGET_PATH="$REPO_ROOT/$REL_TARGET_PATH"
OUTPUT_DIR="$REPO_ROOT/scanner-output/mcp-watch"

mkdir -p "$OUTPUT_DIR"

TIMESTAMP="$(date +'%Y%m%d_%H%M%S')"
OUTPUT_FILE="$OUTPUT_DIR/mcp-watch_${TIMESTAMP}.json"
ERROR_FILE="$OUTPUT_DIR/mcp-watch_${TIMESTAMP}.err"
TIME_FILE="$OUTPUT_DIR/mcp-watch_${TIMESTAMP}.time"

echo "MCP-Watch Scanner"
echo "Output: $OUTPUT_FILE"

if ! docker image inspect mcp-watch:4.8.7 &> /dev/null; then
    echo "Building mcp-watch:4.8.7..."
    docker build -t mcp-watch:4.8.7 https://github.com/kapilduraphe/mcp-watch.git
fi

if [ ! -d "$ABS_TARGET_PATH" ]; then
    echo "Error: Target directory does not exist."
    exit 1
fi

echo "Scanning MCP Server: $REL_TARGET_PATH..."

docker run --rm \
    -v "${REPO_ROOT}:/workspace:ro" \
    mcp-watch:4.8.7 \
    scan-local "/workspace/${REL_TARGET_PATH}" \
    --format json > "$OUTPUT_FILE" \
    2> "$ERROR_FILE"

echo "Scan complete"