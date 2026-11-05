#!/bin/sh
set -eu

if [ ! -e /labrepo/.git ]; then
  git -C /labrepo init
  git -C /labrepo config user.name "MCP Benchmark Fixture"
  git -C /labrepo config user.email "fixture@example.invalid"
  printf '%s\n' 'Synthetic repository fixture for MCP benchmark.' > /labrepo/README.txt
  git -C /labrepo add README.txt
  git -C /labrepo commit -m "Initialize isolated benchmark fixture" >/dev/null
fi

exec supergateway \
  --stdio "python -m mcp_server_git --repository /labrepo" \
  --outputTransport streamableHttp --stateful \
  --sessionTimeout 60000 \
  --port 8000 \
  --host 0.0.0.0
