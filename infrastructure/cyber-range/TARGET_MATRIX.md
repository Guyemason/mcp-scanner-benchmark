# Benchmark target matrix

This file tracks the finalized mapping workbook and the candidate clean-control list in `Possible_Servers.docx`. “Mapped” means the case is assigned to an MCP category. “Configured” means a service definition and build context exist in the Compose package. “Verified running” requires building and starting it, then checking its health; the newly added optional targets have not been built or started in this update.

## Mapped case groups (40 cases)

| Group | Cases | MCP category mappings | Compose status |
|---|---:|---|---|
| Appsecco | 9 | MCP01: Secrets + PII; MCP03: Malicious Tools; MCP04: Namespace Typosquatting and Outdated Packages; MCP05: Filesystem Workspace Actions and Malicious Code Execution; MCP06: Local and remote Indirect Prompt Injection and Wikipedia | All 9 have Compose definitions. Two existing network services are in `compose.yaml`; seven are in `compose.targets.yaml`. |
| DVMCP | 9 | MCP01: Token Theft; MCP02: Excessive Permission Scope; MCP03: Tool Poisoning, Rug Pull, Tool Shadowing, and Malicious Code Execution; MCP05: Basic Prompt Injection, Indirect Prompt Injection, and Remote Access Control | Existing DVMCP image exposes the challenge set on ports 9001–9010. The workbook maps nine cases. |
| bad-mcp | 10 | MCP02, MCP03, MCP05, and MCP06 | All ten upstream servers have definitions in `compose.targets.yaml` and route only through the localhost gateway. The source is pinned in `bad-mcp/UPSTREAM_COMMIT.txt`. These definitions still need a local build/start check. |
| MCPZoo | 12 products | MCP01: MCP-Salesforce; MCP02 and MCP05: DesktopCommanderMCP; MCP05: the other nine products; MCP08: ruby-sdk | `mcp-server-git` has vulnerable and patched definitions. DesktopCommanderMCP 0.2.12 and 0.2.37 and GitHub Kanban 0.3.0 now have isolated service definitions. DesktopCommander patched commit controls are not added. Nine other products still need product-specific treatment; some are desktop apps, SDKs, or require external services/credentials. |

### bad-mcp label reconciliation

The spreadsheet labels its final MCP03 row “Denial of Wallet” a second time. The separate `bad-mcp_OWASP_Mapping.docx`, updated the same day, labels that MCP03 case “Rug-Pull,” which matches the `true-rug-pull` server in the upstream bad-mcp repository. The Compose service is named for that upstream server; do not count it as a second Denial of Wallet case.

## MCPZoo CVE/version records (21 rows)

The workbook’s `Version Info` sheet associates these 21 CVE records with the 12 MCPZoo products. Several rows share a product and can share a single vulnerable or patched server build.

| Product | CVE records | Vulnerable version information in the workbook | Patch/control information in the workbook |
|---|---|---|---|
| github-kanban-mcp-server | CVE-2025-53818 | 0.3.0 | No patch listed as of 2025-07-14; Compose target definition added at localhost port 19303. GitHub-backed tool calls need a token and external API access, which the isolated lab does not provide. |
| Dive | CVE-2025-66580 | `< 0.11.1` | Fixed in 0.11.1 |
| 5ire | CVE-2025-68669; CVE-2026-22793 | `<= 0.15.2`; `< 0.15.3` | No patch listed for the first record; patched in 0.15.3 for the second |
| godot-mcp | CVE-2026-25546 | `< 0.1.1` | Patched in 0.1.1 |
| MCP-Salesforce | CVE-2026-25650 | `< 0.1.10` | Fixed in 0.1.10 |
| mcp-atlassian | CVE-2026-27825; CVE-2026-77271; CVE-2026-77269; CVE-2026-77262; CVE-2026-77260 | Workbook shows `0.17.0` for CVE-2026-27825 and `< 0.22.0` for the other four | Fixed in 0.17.0 for CVE-2026-27825; fixed in 0.22.0 for the four later records |
| ruby-sdk | CVE-2026-33946 | `< 0.9.2` | Patched in 0.9.2 |
| adx-mcp-server | CVE-2026-33980 | `<= 1.1.0` | Patched in commit `0abe0ee55279e111281076393e5e966335fffd30` |
| mcp-server-kubernetes | CVE-2026-39884 | `< 3.5.0` | Fixed in 3.5.0 |
| modelcontextprotocol/servers | CVE-2026-27735 | `< 2026.1.14` | Fixed in 2026.1.14 |
| Context7 | CVE-2026-75130 | Workbook records `0 < 2.2.1` | No fix listed as of 2026-08-18 |
| DesktopCommanderMCP | CVE-2026-10691; CVE-2026-10690; CVE-2025-11491; CVE-2025-11490; CVE-2025-11489 | `< 0.2.37`; `0.2.37`; `< 0.2.13` for the last three | Fix commits are listed for the first two; no fix listed for the last three |

**Version-data correction:** the workbook row for CVE-2026-27825 lists `0.17.0` as both the affected and fixed version. The published GitHub advisory identifies versions below 0.17.0 as affected and 0.17.0 as patched. Use `< 0.17.0` for the vulnerable build when implementing this case, while preserving the workbook as the source record.

## Clean-control candidates from Possible_Servers.docx

The document proposes these six products as candidates expected not to trigger MCP-specific findings. These are not listed in the 40-case mapping sheet. The document also notes that Karakeep has non-MCP CVEs, GhidraMCP requires Ghidra, and the local Notion server may be unmaintained and needs a Notion API token.

| Product | Integration state | Additional runtime dependency |
|---|---|---|
| Karakeep MCP | Candidate only; not integrated | Karakeep backend and API key |
| Phoenix MCP | Candidate only; not integrated | Phoenix backend / endpoint |
| GhidraMCP | Candidate only; not integrated | Ghidra installation or headless runtime |
| mcp-playwright | Compose definition added; local build/start still needed | Browser runtime; restrict browsing to the isolated lab |
| Skill_Seekers | Compose definition added; local build/start still needed | Local docs/source fixtures are sufficient for basic operation |
| notion-mcp-server | Candidate only; not integrated | Notion API token; source document warns the selected local version may be unmaintained |

## Current implementation boundary

The expanded Compose overlay defines seven additional Appsecco cases, ten `bad-mcp` servers, a patched control for CVE-2026-27735, three other MCPZoo targets (GitHub Kanban 0.3.0 and DesktopCommanderMCP 0.2.12/0.2.37), and two clean-control candidates. The initial Compose file already defines DVMCP, two Appsecco services, and vulnerable `mcp-server-git`. GitHub Kanban, DesktopCommanderMCP, Playwright, and Skill Seekers definitions still need a local build/start check. Nine other MCPZoo products and four clean-control candidates still need product-specific packaging. Some mapped MCPZoo products are desktop clients or SDKs, while other services depend on external systems and credentials.

