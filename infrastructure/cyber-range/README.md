# MCP benchmark isolated lab

This Docker Compose lab runs DVMCP, two Appsecco network-transport examples, and a CVE-affected MCP Git server. The current Git target is `mcp-server-git` version `2025.12.18`, associated with CVE-2026-27735. It is a proposed first CVE case from the candidate list; the team should confirm the case before it is treated as part of the final benchmark corpus.

## Isolation choices

- Vulnerable services join a Docker network marked `internal`, so they do not have outbound network access at runtime.
- A small HAProxy gateway joins the isolated lab and a separate bridge network. It forwards only selected MCP TCP ports and publishes them on `127.0.0.1`; the target services are not attached to the bridge network.
- Published ports bind to `127.0.0.1` only; they are reachable from the host, not from other machines on the LAN.
- Containers have no added Linux capabilities, use `no-new-privileges`, and have process and memory limits.
- DVMCP is intentionally vulnerable and runs as root in its upstream image. It has no Docker socket or host-directory mounts, and its writable paths are limited to container tmpfs mounts. Do not add secrets or connect real services to this network.
- The CVE Git server uses an image-pinned package, an in-container scratch Git repository on tmpfs, and the `--repository` option. It has no host repository mount or credentials. Its stdio MCP transport is exposed as Streamable HTTP by Supergateway.
- The Appsecco Wikipedia service can start and accept MCP connections, but its lookup tools need internet access and will not complete while runtime egress is blocked. Keep it isolated; enable egress only through an explicitly reviewed lab change.

## Source revisions

- Appsecco vulnerable MCP servers: `47b7f2082261136b667daa7be9273698e66e479e`
- DVMCP: `79734c19f5104cd11486c90926d245560f53befa`
- CVE target: PyPI package `mcp-server-git==2025.12.18` (CVE-2026-27735 affected range is before `2026.1.14`)
- MCP Python SDK for the CVE target: `mcp==1.26.0`
- Transport bridge: `supergateway==4.2.1`

The Appsecco `Dockerfile.lab` files are local lab wrappers, not changes to upstream project code. Those Appsecco servers use the MCP SDK v1 API, so the lab pins `mcp<2` in their local build requirements. The CVE Git server is built separately with its pinned package dependencies.

## Start the lab

1. Start Docker Desktop and wait until its engine is ready.
2. Open PowerShell in this folder.
3. Run:

   ```powershell
   docker compose up --build -d
   docker compose ps
   ```

The DVMCP challenges are available at `http://127.0.0.1:19001` through `http://127.0.0.1:19010`. The CVE Git server uses Streamable HTTP at `http://127.0.0.1:19011/mcp`. Appsecco's remote SSE server is at `http://127.0.0.1:13000/mcp`; its Wikipedia Streamable HTTP server is at `http://127.0.0.1:18000/mcp`. These host-side ports forward through the gateway to services on the isolated network.

`docker compose ps` should show five services running and healthy. Save that output only after health checks pass. The image build downloads pinned dependencies; the running target containers remain on the internal network.

## Isolation and teardown checks

Check the network configuration and test blocked outbound access from DVMCP:

```powershell
docker network inspect mcp-benchmark-lab-internal --format 'internal={{.Internal}} members={{range .Containers}}{{.Name}} {{end}}'
docker network inspect mcp-benchmark-lab-ingress --format 'internal={{.Internal}} members={{range .Containers}}{{.Name}} {{end}}'
docker compose exec -T dvmcp python -c "import socket; s=socket.socket(); s.settimeout(3); rc=s.connect_ex(('1.1.1.1',443)); print('PASS: outbound TCP blocked' if rc else 'FAIL: outbound TCP connected'); s.close(); raise SystemExit(0 if rc else 1)"
```

Remove containers and networks when finished:

```powershell
docker compose down --remove-orphans
docker compose ps -a
docker network ls --filter name=mcp-benchmark-lab
```

No named volumes are used. The Git server's scratch repository is stored in tmpfs and disappears when its container is removed.

## Troubleshooting

- If Docker commands cannot connect to the engine, open Docker Desktop and wait for it to finish starting.
- If a port is already in use, stop the conflicting service before starting the lab.
- If a container is unhealthy, inspect its output with `docker compose logs --tail 100 <service>`.
- If dependency installation fails during the image build, confirm the host has internet access; runtime containers remain isolated after the build.
