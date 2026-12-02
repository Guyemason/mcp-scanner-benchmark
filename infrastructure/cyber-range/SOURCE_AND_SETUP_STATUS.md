# Source and setup coverage

This inventory separates three things that are easy to confuse: upstream source in the repository, a reproducible lab setup, and a target that has been built and verified at runtime. A source snapshot or Dockerfile alone does not prove that a target is running or that a scanner can use it.

The team's current scanner scope is **38 of 48 cases**. The remaining ten source-only cases are held out as blockers. This is a scope decision, not a claim that 38 services have all passed health, MCP initialization, and behavioral checks, or that the 40 rows in the finalized mapping workbook equal 48 separate Docker containers.

## Runtime target groups

| Group | Upstream source in package | Lab setup in package | Notes |
|---|---|---|---|
| Appsecco (9 cases) | The vulnerable-server source files, package manifests, per-server READMEs, root README, and license are under `appsecco/`. The source revision is recorded in `README.md`. | Each of the nine server folders has a `Dockerfile.lab`; the Compose services and gateway routes are in `compose.yaml` and `compose.targets.yaml`. | The `Dockerfile.lab` files are local build wrappers around the included server code. |
| DVMCP (9 mapped cases) | Challenge implementations, shared code, and upstream documentation are under `dvmcp/`. The source revision is recorded in `README.md`. | `dvmcp/Dockerfile`, `dvmcp/supervisord.conf`, startup scripts, and the root Compose service provide the lab setup. One container exposes the ten challenge ports. | Ten ports do not mean ten mapped workbook cases. |
| bad-mcp (10 cases) | All ten server implementations and their licenses are in `bad-mcp/`; `bad-mcp/UPSTREAM_COMMIT.txt` pins the upstream revision. | Each server has its own `Dockerfile`; service definitions, isolation settings, and gateway routes are in `compose.targets.yaml` and `haproxy.targets.cfg`. | Use the root lab Compose files, not the upstream standalone Compose network. |
| MCPZoo/CVE runtime targets | Exact source snapshots, package artifacts, and revision identifiers are recorded in `SOURCE_PROVENANCE.md` under `cve/`. | Available lab services use the target-specific Dockerfile plus root Compose and gateway configuration. The service/build definitions are not a substitute for a successful build/start check. | Some targets need an external account, service, or egress and are not fully functional without a separately approved fixture plan. Atlassian's minimal OAuth/header mode exposes its tool list without bundled credentials; it does not provide a Jira/Confluence backend. |
| Clean runtime controls | Source is under `clean/` or the patched Git source snapshot under `cve/mcp-server-git/source/`; revisions are listed in `SOURCE_PROVENANCE.md`. | Playwright and Skill Seekers use their `Dockerfile.lab` files; Phoenix uses its source Dockerfile and the opt-in `clean-phoenix` Compose profile with a disposable PostgreSQL service; the patched Git control uses its target Dockerfile and Compose definition. | A healthy container or open port does not establish a clean security result. |

For exact CVE package versions, source paths, and upstream pins, use [`SOURCE_PROVENANCE.md`](SOURCE_PROVENANCE.md). For the Compose targets and workbook mapping, use [`TARGET_MATRIX.md`](TARGET_MATRIX.md).

## Ten source-only cases held out of the live runtime set

Each row has a pinned upstream source snapshot in the repository. None currently has a lab-specific Compose service for the selected case. Their upstream source README/build instructions are retained where provided; these do not create an isolated MCP runtime by themselves.

| Case | Target | Included upstream source | What is still needed for a live lab target |
|---|---|---|---|
| CVE-002 | Dive | `cve/dive/source` (v0.11.0) | A disposable Electron desktop host/runtime and a controlled MCP child-server fixture. Otherwise scan the source directory if the scanner supports source-path input. |
| CVE-003 | 5ire | `cve/fiveire/source` (v0.15.2) | A disposable Electron desktop host/runtime and a controlled MCP child-server fixture. Otherwise scan the source directory if supported. |
| CVE-004 | godot-mcp | `cve/godot-mcp/source` (v0.1.0 vulnerable source) | Godot engine plus a disposable project and isolated stdio host, or source-path scanning. |
| CVE-005 | MCP Salesforce Connector | `cve/mcp-salesforce/source` (v0.1.9) | A safe local Salesforce API fixture/mock or a separately approved disposable Salesforce tenant; no real credentials belong in the lab. Source-path scanning is the alternative. |
| CVE-007 | MCP Ruby SDK | `cve/ruby-sdk/source` (v0.9.1) | A small vulnerable MCP application fixture using the SDK; the SDK alone is a library, not a running target. Source-path scanning is the alternative. |
| CVE-008 | Azure Data Explorer MCP | `cve/adx-mcp/source` (v1.1.0) | An isolated ADX-compatible test backend and test identity, or source-path scanning. No Azure credentials are included. |
| CVE-009 | MCP Server Kubernetes | `cve/mcp-server-kubernetes/source` (v3.4.0) | A disposable in-range Kubernetes cluster and restricted service account, or source-path scanning. Do not mount a workstation kubeconfig. |
| CLEAN-001 | Karakeep MCP | `clean/karakeep/source` (pinned revision in `SOURCE_PROVENANCE.md`) | A disposable Karakeep backend and test API key for runtime; alternatively scan the included source directory. |
| CLEAN-003 | GhidraMCP | `clean/ghidramcp/source` (pinned revision in `SOURCE_PROVENANCE.md`) | Ghidra plus a disposable binary/project and plugin runtime; alternatively scan the included source directory. |
| CLEAN-006 | Notion MCP server | `clean/notion-mcp-server/source` (pinned revision in `SOURCE_PROVENANCE.md`) | A mock Notion API or separately approved test token; upstream notes the selected server is not actively maintained. Source-path scanning is the alternative. |

## Completion boundary

- **Source coverage:** upstream source snapshots are present for the runtime groups and the ten held-out cases. `SOURCE_PROVENANCE.md` records exact tags, commits, package integrity values, licenses, and known metadata discrepancies for the pinned MCPZoo and clean-control snapshots.
- **Setup coverage:** Dockerfiles/Compose/gateway setup for the current 38-case scope is in the paths above. The ten held-out cases have source and upstream setup material, but not a lab-specific live service or an approved backend fixture.
- **Scanner handoff:** source-only cases are usable only if the scanner accepts a local source directory or archive. Confirm that input mode with the scanner owners; MCP server endpoint checks do not scan source code automatically.
- **Runtime verification:** record image build, container health, MCP initialization, and tool behavior separately. This document does not claim every target passed all four checks.
- **Context7 CVE-2026-75130:** upstream states the issue was server-side and fixed on the hosted backend on 2026-02-23; the npm client version is not a validated vulnerable/fixed boundary. The local 2.2.0 package source does not include the backend or a pre-fix fixture. See `TARGET_MATRIX.md` and `SOURCE_PROVENANCE.md`.
- **No push performed:** edits to this inventory are local until the repository owner chooses to commit and push them.
