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

## Expanded mapped case suite

The original `compose.yaml` preserves the first reproducible lab setup. The optional `compose.targets.yaml` defines the remaining Appsecco cases, ten `bad-mcp` servers, a patched Git MCP control, two DesktopCommanderMCP versions, GitHub Kanban 0.3.0, two proposed clean-control candidates, and opt-in profiles for MCP Atlassian 0.16.0 and Context7 2.2.0. Both stacks use the internal lab network and the localhost-only HAProxy gateway. New targets must be built and checked locally before they are considered verified.

The `bad-mcp` upstream source is pinned at commit `0d66abba39dae941c1855262650609f856b53005`. Its ten MCP servers are attacker-controlled behavior demonstrations, not ordinary buggy applications. Use them only as benchmark targets inside this isolated range. The upstream standalone Compose file is retained for reference; use the root Compose command below so the services stay behind this lab's gateway.

Build and start the expanded suite from this folder:

```powershell
docker compose -f compose.yaml -f compose.targets.yaml up --build -d
docker compose -f compose.yaml -f compose.targets.yaml ps
```

The added Appsecco targets are available through the gateway at `http://127.0.0.1:19012` through `http://127.0.0.1:19018`. The `bad-mcp` targets are available at `http://127.0.0.1:19101/sse` through `http://127.0.0.1:19110/sse`. The patched Git control is at `http://127.0.0.1:19201/mcp`; the vulnerable version remains at `http://127.0.0.1:19011/mcp`. DesktopCommanderMCP versions 0.2.12 and 0.2.37 are routed at ports 19301 and 19302; GitHub Kanban 0.3.0 is at 19303. The proposed Playwright and Skill Seekers controls are at ports 19401 and 19402.

### Optional MCPZoo network targets

MCP Atlassian and Context7 are opt-in because their normal tool calls depend on external services. Their source is pinned in the package; enabling these profiles does not grant them network egress.

Start MCP Atlassian (MCP endpoint `http://127.0.0.1:19306/mcp`):

```powershell
docker compose -f compose.yaml -f compose.targets.yaml --profile mcpzoo-atlassian up --build -d gateway mcpzoo-atlassian-0-16-0
docker compose -f compose.yaml -f compose.targets.yaml ps mcpzoo-atlassian-0-16-0 gateway
```

The profile sets upstream's minimal OAuth/header mode so the MCP tool catalog is available without an Atlassian account or bundled secrets. Actual Jira and Confluence operations still need a disposable test tenant and per-request credentials. No token or tenant URL is bundled. Because the server filters its tools based on service configuration, rebuild/recreate the service after changing this setting.

Start Context7 (MCP endpoint `http://127.0.0.1:19310/mcp`):

```powershell
docker compose -f compose.yaml -f compose.targets.yaml --profile mcpzoo-context7 up --build -d gateway mcpzoo-context7-2-2-0
docker compose -f compose.yaml -f compose.targets.yaml ps mcpzoo-context7-2-2-0 gateway
```

Context7's local HTTP service is packaged from its pinned source, but documentation lookups call the external Context7 service and will not complete with lab egress blocked. Keep that network boundary in place; use the service for source/build analysis and MCP initialization unless the team approves a separate fixture or egress design. For CVE-2026-75130, upstream says the flaw was server-side and fixed on 2026-02-23; the npm package version is not a validated vulnerable-version boundary. See `TARGET_MATRIX.md` before treating Context7 as a vulnerable case.

### Optional Phoenix clean-control candidate

Phoenix and its disposable PostgreSQL database can be started together from the pinned source snapshot. The local MCP endpoint is `http://127.0.0.1:19403/mcp`; the database uses tmpfs and is discarded when the containers are removed.

```powershell
docker compose -f compose.yaml -f compose.targets.yaml --profile clean-phoenix up --build -d gateway clean-phoenix-db clean-phoenix
docker compose -f compose.yaml -f compose.targets.yaml ps clean-phoenix-db clean-phoenix gateway
```

This is a proposed clean control, not a confirmed baseline. Healthy status and localhost port checks have been reported; MCP initialization and a known fixture dataset still need review before using it in benchmark results.

Stop optional services without taking down the rest of the project:

```powershell
docker compose -f compose.yaml -f compose.targets.yaml stop mcpzoo-atlassian-0-16-0
docker compose -f compose.yaml -f compose.targets.yaml stop mcpzoo-context7-2-2-0
docker compose -f compose.yaml -f compose.targets.yaml stop clean-phoenix clean-phoenix-db
```

Healthy status and localhost reachability have been reported for the Atlassian, Context7, and Phoenix targets. A TCP health check only reports that a local listener is accepting connections; it does not establish successful MCP initialization, access to an external backend, or vulnerability detection.

The DVMCP and Appsecco challenge groups already present in `compose.yaml` remain part of the expanded suite. DVMCP's ten server ports expose the challenge service, while the mapping workbook lists nine DVMCP cases. The workbook's 40 mapped cases are case mappings, not 40 distinct Docker images.

Stop the expanded suite using the same Compose files:

```powershell
docker compose -f compose.yaml -f compose.targets.yaml down --remove-orphans
```

Pinned source snapshots are included for all 12 finalized MCPZoo products and the four remaining clean-control candidates. Several cannot be deployed as standalone network containers: Dive and 5ire are desktop hosts, the Ruby item is an SDK, GodotMCP requires the Godot engine, and Salesforce, ADX, Kubernetes, and Notion need external backends or credentials. Source availability is not runtime verification. Playwright, Skill Seekers, Phoenix, and the other proposed clean controls are candidates only, not confirmed clean baselines. See `TARGET_MATRIX.md` and `SOURCE_PROVENANCE.md` for exact source pins, case mappings, and remaining prerequisites. The 40 mapped cases are not 40 independent Docker containers.

See [`SOURCE_AND_SETUP_STATUS.md`](SOURCE_AND_SETUP_STATUS.md) for the current 38/48 scanner scope, source/setup coverage by target group, and the ten source-only cases held out pending a scanner-path or safe runtime plan.

