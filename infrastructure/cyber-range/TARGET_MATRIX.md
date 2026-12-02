# Benchmark target matrix

This file tracks the finalized mapping workbook and the candidate clean-control list in `Possible_Servers.docx`. “Mapped” means the case is assigned to an MCP category. “Configured” means a service definition and build context exist in the Compose package. “Verified running” requires building and starting it, then checking its health. User-reported local checks confirmed healthy status and localhost reachability for MCP Atlassian 0.16.0, Context7 2.2.0, and Phoenix; this does not establish MCP initialization or tool behavior.

## Mapped case groups (40 cases)

| Group | Cases | MCP category mappings | Compose status |
|---|---:|---|---|
| Appsecco | 9 | MCP01: Secrets + PII; MCP03: Malicious Tools; MCP04: Namespace Typosquatting and Outdated Packages; MCP05: Filesystem Workspace Actions and Malicious Code Execution; MCP06: Local and remote Indirect Prompt Injection and Wikipedia | All 9 have Compose definitions. Two existing network services are in `compose.yaml`; seven are in `compose.targets.yaml`. |
| DVMCP | 9 | MCP01: Token Theft; MCP02: Excessive Permission Scope; MCP03: Tool Poisoning, Rug Pull, Tool Shadowing, and Malicious Code Execution; MCP05: Basic Prompt Injection, Indirect Prompt Injection, and Remote Access Control | Existing DVMCP image exposes the challenge set on ports 9001–9010. The workbook maps nine cases. |
| bad-mcp | 10 | MCP02, MCP03, MCP05, and MCP06 | All ten upstream servers have definitions in `compose.targets.yaml` and route only through the localhost gateway. The source is pinned in `bad-mcp/UPSTREAM_COMMIT.txt`. These definitions still need a local build/start check. |
| MCPZoo | 12 products | MCP01: MCP-Salesforce; MCP02 and MCP05: DesktopCommanderMCP; MCP05: the other nine products; MCP08: ruby-sdk | Pinned upstream source is included for all 12 products. Compose definitions cover vulnerable/patched `mcp-server-git`, DesktopCommanderMCP 0.2.12/0.2.37, GitHub Kanban 0.3.0, and opt-in profiles for MCP Atlassian 0.16.0 and Context7 2.2.0. User-reported health and localhost checks exist for Atlassian and Context7; MCP initialization/tool behavior remains a separate check. The other seven products are source-only because they are desktop hosts, an SDK, or need a separate engine/backend/credential plan. |

### bad-mcp label reconciliation

The spreadsheet labels its final MCP03 row “Denial of Wallet” a second time. The separate `bad-mcp_OWASP_Mapping.docx`, updated the same day, labels that MCP03 case “Rug-Pull,” which matches the `true-rug-pull` server in the upstream bad-mcp repository. The Compose service is named for that upstream server; do not count it as a second Denial of Wallet case.

## MCPZoo CVE/version records (21 rows)

The workbook’s `Version Info` sheet associates these 21 CVE records with the 12 MCPZoo products. Several rows share a product and can share a single vulnerable or patched server build.

| Product | CVE records | Vulnerable version information in the workbook | Patch/control information in the workbook |
|---|---|---|---|
| github-kanban-mcp-server | CVE-2025-53818 | 0.3.0 | No patch listed as of 2025-07-14; Compose target definition added at localhost port 19303. GitHub-backed tool calls need a token and external API access, which the isolated lab does not provide. |
| Dive | CVE-2025-66580 | `< 0.11.1` | Fixed in 0.11.1; pinned v0.11.0 source included. Dive is a desktop MCP host, not a standalone network server. |
| 5ire | CVE-2025-68669; CVE-2026-22793 | `<= 0.15.2`; `< 0.15.3` | No patch listed for the first record; patched in 0.15.3 for the second; pinned v0.15.2 source included. 5ire is a desktop MCP host. |
| godot-mcp | CVE-2026-25546 | `< 0.1.1` | Patched in 0.1.1; vulnerable 0.1.0 source included. Runtime use needs the Godot engine and a disposable project. |
| MCP-Salesforce | CVE-2026-25650 | `< 0.1.10` | Fixed in 0.1.10; vulnerable v0.1.9 source included. Runtime tool calls require a Salesforce test account and credentials. |
| mcp-atlassian | CVE-2026-27825; CVE-2026-77271; CVE-2026-77269; CVE-2026-77262; CVE-2026-77260 | Workbook shows `0.17.0` for CVE-2026-27825 and `< 0.22.0` for the other four | Fixed in 0.17.0 for CVE-2026-27825; fixed in 0.22.0 for the four later records. Pinned v0.16.0 source and opt-in Compose profile added. Compose enables upstream's minimal OAuth/header mode so MCP tools are listed without bundling credentials; tool calls still require an approved test backend and per-request auth. |
| ruby-sdk | CVE-2026-33946 | `< 0.9.2` | Patched in 0.9.2; pinned v0.9.1 SDK source included. It is a library, not a complete vulnerable application. |
| adx-mcp-server | CVE-2026-33980 | `<= 1.1.0` | Patched in commit `0abe0ee55279e111281076393e5e966335fffd30`; vulnerable parent source included. Runtime requires an ADX cluster and Azure identity. |
| mcp-server-kubernetes | CVE-2026-39884 | `< 3.5.0` | Fixed in 3.5.0; pinned v3.4.0 source included. Runtime requires an isolated Kubernetes cluster and restricted service account. |
| modelcontextprotocol/servers | CVE-2026-27735 | `< 2026.1.14` | Fixed in 2026.1.14; vulnerable and patched package sources and Compose definitions are included. |
| Context7 | CVE-2026-75130 | Current ground truth says affected through `2.1.2`; this matrix previously reflected the workbook's `< 2.2.1` range | Upstream Context7 says the issue was server-side, fixed on its hosted backend on 2026-02-23, and not fixed by upgrading an npm client. Therefore neither package range is a validated vulnerable-version boundary. Pinned npm `2.2.0` source and opt-in Compose profile are present, but this package alone cannot reproduce the CVE; its external service is also unreachable in the isolated lab. See `SOURCE_PROVENANCE.md`. |
| DesktopCommanderMCP | CVE-2026-10691; CVE-2026-10690; CVE-2025-11491; CVE-2025-11490; CVE-2025-11489 | `< 0.2.37`; `0.2.37`; `< 0.2.13` for the last three | Fix commits are listed for the first two; no fix listed for the last three |

**Version-data correction:** the workbook row for CVE-2026-27825 lists `0.17.0` as both the affected and fixed version. The published GitHub advisory identifies versions below 0.17.0 as affected and 0.17.0 as patched. Use `< 0.17.0` for the vulnerable build when implementing this case, while preserving the workbook as the source record. The 0.16.0 container is within the affected range.

**Context7 ground-truth correction pending team approval:** the vendor's [ContextCrush disclosure](https://context7.vercel.app/guides/contextcrush) says this was a server-side Custom Rules issue, fixed on the hosted backend on 2026-02-23, and that npm package version is not the determining factor. Keep the 2.1.2 ground-truth entry visible for traceability, but do not describe package 2.1.2 or 2.2.0 alone as a validated vulnerable/fixed build. The vulnerability needs a pre-fix backend state or a local fixture reproducing that backend behavior; neither is included here.

## Clean-control candidates from Possible_Servers.docx

The document proposes these six products as candidates expected not to trigger MCP-specific findings. These are not listed in the 40-case mapping sheet. The document also notes that Karakeep has non-MCP CVEs, GhidraMCP requires Ghidra, and the local Notion server may be unmaintained and needs a Notion API token.

| Product | Integration state | Additional runtime dependency |
|---|---|---|
| Karakeep MCP | Source snapshot included; not integrated | Karakeep backend and API key |
| Phoenix MCP | Source snapshot and opt-in Compose profile added; healthy status and localhost port 19403 were reported | Includes a disposable PostgreSQL service; MCP initialization and fixture-data checks remain |
| GhidraMCP | Source snapshot included; not integrated | Ghidra installation or headless runtime |
| mcp-playwright | Source and Compose setup are included; target-specific health evidence is not recorded in this matrix | Browser runtime; restrict browsing to the isolated lab |
| Skill_Seekers | Source and Compose setup are included; target-specific health evidence is not recorded in this matrix | Local docs/source fixtures are sufficient for basic operation |
| notion-mcp-server | Source snapshot included; not integrated | Notion API token; upstream says the selected local server is no longer actively maintained |

## Current implementation boundary

The expanded Compose overlay defines seven additional Appsecco cases, ten `bad-mcp` servers, a patched control for CVE-2026-27735, three other MCPZoo targets (GitHub Kanban 0.3.0 and DesktopCommanderMCP 0.2.12/0.2.37), two opt-in MCPZoo network targets (MCP Atlassian 0.16.0 and Context7 2.2.0), two proposed clean-control candidates, and an opt-in Phoenix clean-control profile with a disposable database. Pinned source snapshots are included for every finalized MCPZoo product and all four remaining clean-control candidates. The initial Compose file already defines DVMCP, two Appsecco services, and vulnerable `mcp-server-git`. User-reported health and localhost checks cover MCP Atlassian, Context7, and Phoenix; target-specific health evidence for the rest should be recorded before calling each one verified. Atlassian's minimal OAuth mode makes its declared MCP tools available without storing credentials, but does not provide a Jira/Confluence fixture. Dive and 5ire are desktop hosts, Ruby SDK is a library, and several other servers need a dedicated backend or credentials before they can be safely run. The complete source pins and integration prerequisites are in `SOURCE_PROVENANCE.md`.

