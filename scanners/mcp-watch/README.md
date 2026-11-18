# MCP-Watch
This directory contains a bash script that runs MCP-Watch as a docker container. Unlike the commercial scanners, MCP-Watch is used for static analysis and does not support scanning for live endpoints. The tool needs to point to the target directory for each scan. Teardown of the MCP-Watch container is handled by the script.

## Tested Version
MCP-Watch: 4.8.7

## Usage
From the repository root:

`bash scanners/mcp-watch/run.sh`

## Output
Local scan results are saved under:

`scanner-output/mcp-watch`

## Current Test Target
Due to the size of the output JSON, the current test target is the DVMCP Easy Challenges.