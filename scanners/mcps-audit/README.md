# MCPS-Audit MCP Scanner
This directory contains the bash script to run MCPS-Audit as in an separate docker container. Unlike the commercial scanners, MCPS-Audit is a static analyzer and does not support live endpoint scanner. Instead, the scanner is pointed towards the target directory for each scan. Teardown of the MCPS-Audit container is handled by the script.

## Tested Version
MCPS-Audit: v1.0.0

## Usage
From the repository root:

`bash scanners/mcps-audit/run.sh`

## Output
Local scan results are saved under:

`scanner-output/mcps-audit`

JSON output contains also contains scan results for the OWASP Agentic AI Top 10. These cannot be excluded from the scan results themselves but will be parsed out when all outputs are normalized.

## Current Test Target
Current test target is the DVMCP Easy Challenges.