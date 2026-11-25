# Cisco MCP Scanner

This directory contains the benchmark wrapper for Cisco MCP Scanner.

## Tested Version

Cisco AI MCP Scanner: 4.8.5

## Analyzer

YARA

## Usage

From the repository root:

    bash scanners/cisco/run.sh http://127.0.0.1:18000/mcp

If no target is provided, the script defaults to:

    http://127.0.0.1:18000/mcp

## Output

Local scan results are saved under:

    scanner-output/cisco/

Each run produces:

- Raw JSON output
- stderr output
- Elapsed runtime

The scanner-output directory is ignored by Git.

## Current Test Target

The current smoke-test target is the Appsecco Wikipedia MCP server exposed through the cyber-range gateway on port 18000.

## Notes

The wrapper currently uses Cisco's YARA analyzer and raw JSON output.

This mode does not require an external LLM API.
