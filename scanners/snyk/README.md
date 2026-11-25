# Snyk Agent Scan

This directory contains the benchmark wrapper for Snyk Agent Scan.

## Pinned Version

Snyk Agent Scan: 0.6.9

## Authentication

A valid Snyk token must be available in the current shell:

    export SNYK_TOKEN='YOUR_TOKEN'

Do not commit the token to this repository.

The runner only checks whether SNYK_TOKEN is set. It does not print the token value.

## Usage

From the repository root:

    bash scanners/snyk/run.sh http://127.0.0.1:18000/mcp

The script converts the HTTP target into the Streamable HTTP format required by Snyk.

Example:

    http://127.0.0.1:18000/mcp

becomes:

    streamable-http:127.0.0.1:18000/mcp

## Output

Local scan results are saved under:

    scanner-output/snyk/

Each run produces:

- Raw JSON output
- stderr output
- Elapsed runtime

The scanner-output directory is ignored by Git.

## Current Test Target

The current smoke-test target is the Appsecco Wikipedia MCP server exposed through the cyber-range gateway on port 18000.

## Example Finding

Against the Wikipedia MCP target, Snyk identified an untrusted_content risk affecting all three exposed tools.
