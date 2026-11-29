#!/usr/bin/env bash
set -u

TARGET="${1:-http://127.0.0.1:18000/mcp}"
SNYK_VERSION="0.6.9"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
OUTPUT_DIR="$REPO_ROOT/scanner-output/snyk"

mkdir -p "$OUTPUT_DIR"

TIMESTAMP="$(date +'%Y%m%d_%H%M%S')"
OUTPUT_FILE="$OUTPUT_DIR/snyk_${TIMESTAMP}.json"
ERROR_FILE="$OUTPUT_DIR/snyk_${TIMESTAMP}.err"
TIME_FILE="$OUTPUT_DIR/snyk_${TIMESTAMP}.time"

if [[ -z "${SNYK_TOKEN:-}" ]]; then
    echo "ERROR: SNYK_TOKEN is not set."
    echo "Set it in your shell before running this script."
    exit 1
fi

# Convert:
# http://127.0.0.1:18000/mcp
# into:
# streamable-http:127.0.0.1:18000/mcp
TARGET_NO_SCHEME="${TARGET#http://}"
TARGET_NO_SCHEME="${TARGET_NO_SCHEME#https://}"

if [[ "$TARGET" == */sse ]]; then
    SNYK_TARGET="sse:${TARGET_NO_SCHEME}"
else
    SNYK_TARGET="streamable-http:${TARGET_NO_SCHEME}"
fi

echo "Snyk Agent Scan"
echo "Version: $SNYK_VERSION"
echo "Target: $SNYK_TARGET"
echo "Output: $OUTPUT_FILE"
echo
echo "Running scan..."

if /usr/bin/time \
    -f "elapsed_seconds=%e" \
    -o "$TIME_FILE" \
    uvx "snyk-agent-scan@$SNYK_VERSION" scan \
        "$SNYK_TARGET" \
        --dangerously-run-mcp-servers \
        --json \
        > "$OUTPUT_FILE" \
        2> "$ERROR_FILE"
then
    echo "Snyk scan completed successfully."
    cat "$TIME_FILE"
    echo "Raw output: $OUTPUT_FILE"

    if [[ -s "$ERROR_FILE" ]]; then
        echo "Scanner also produced stderr output:"
        cat "$ERROR_FILE"
    fi
else
    STATUS=$?
    echo "Snyk scan failed with exit code $STATUS."
    echo "Error output:"
    cat "$ERROR_FILE"
    exit "$STATUS"
fi
