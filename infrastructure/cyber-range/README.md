# MCP benchmark isolated lab

This is the month-one Docker lab for the MCP Scanner Benchmark. It runs the DVMCP challenge set and the two Appsecco network-transport examples selected from the team's mapping: remote indirect prompt injection and Wikipedia Streamable HTTP.

## Isolation choices

- Vulnerable services join a Docker network marked `internal`, so they do not have outbound network access at runtime.
- A small HAProxy gateway joins the isolated lab and a separate bridge network. It forwards only the selected MCP TCP ports and publishes them on `127.0.0.1`; the vulnerable services themselves are not attached to the bridge network.
- Published ports bind to `127.0.0.1` only; they are reachable from the host, not from other machines on the LAN.
- Containers have no added Linux capabilities, use `no-new-privileges`, and have process and memory limits.
- DVMCP is intentionally vulnerable and runs as root in its upstream image. It has no Docker socket or host-directory mounts, and its writable paths are limited to container tmpfs mounts. Do not add secrets or connect real services to this network.
- The Appsecco Wikipedia service can start and accept MCP connections, but its lookup tools need internet access and will not complete while runtime egress is blocked. Keep it isolated for the sprint; enable egress only through an explicitly reviewed lab change.

## Source revisions

- Appsecco vulnerable MCP servers: `47b7f2082261136b667daa7be9273698e66e479e`
- DVMCP: `79734c19f5104cd11486c90926d245560f53befa`

The two `Dockerfile.lab` files are local lab wrappers and are not changes to upstream project code.

Both selected upstream servers use the MCP SDK's v1 `FastMCP` API. The lab pins `mcp<2` in their local build requirements so Docker does not install the incompatible v2 API.

## Start the lab

1. Start Docker Desktop and wait until its engine is ready.
2. Open PowerShell in this folder.
3. Run:

   ```powershell
   docker compose up --build -d
   docker compose ps
   ```

The DVMCP challenges are available on `http://127.0.0.1:19001` through `http://127.0.0.1:19010`. Appsecco's remote SSE server is at `http://127.0.0.1:13000/mcp`; its Wikipedia Streamable HTTP server is at `http://127.0.0.1:18000/mcp`. These host-side ports forward through the gateway to the isolated services.

`docker compose ps` should show the four services as running and healthy. Save that output or a screenshot as milestone evidence only after the health checks pass.

## Stop and remove the lab

```powershell
docker compose down --remove-orphans
```

This removes the containers and the internal Docker network. No named volumes are used.

## Troubleshooting

- If Docker commands cannot connect to the engine, open Docker Desktop and wait for it to finish starting.
- If a port is already in use, stop the conflicting service before starting the lab.
- If a container is unhealthy, inspect its output with `docker compose logs --tail 100 <service>`.
- If dependency installation fails during the image build, confirm the host has internet access; runtime containers remain isolated after the build.
