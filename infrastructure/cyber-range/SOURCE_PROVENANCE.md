# Source provenance and integration status

The `source/` directories contain upstream source snapshots for the finalized MCPZoo CVE products and the proposed clean controls. Each snapshot is pinned to a tag, commit, or exact registry artifact so the team can identify what was packaged. The upstream project licenses are retained beside their code.

Source present in this package does not mean a target has been built, started, or verified. Check the integration column before treating a target as runtime-ready. No real cloud accounts, API tokens, kubeconfigs, Ghidra installation, or personal data are included.

## Finalized MCPZoo products

| Product | Workbook cases / version | Source path | Pinned source | Runtime classification and remaining requirement |
|---|---|---|---|---|
| `mcp-server-git` | CVE-2026-27735; affected before 2026.1.14 | `cve/mcp-server-git/source/2025.12.18`, `source/2026.1.14` | Exact PyPI source distributions; each extracted snapshot includes package version metadata and its upstream lockfile | Vulnerable and patched container definitions already exist. Existing local lab checks are documented in `README.md`. |
| GitHub Kanban MCP | CVE-2025-53818; 0.3.0 | `cve/github-kanban-mcp-server/source/npm-0.3.0/package` | Exact npm 0.3.0 package; npm registry integrity `sha512-0+zHnhB/ON+npWfB7ZptS5OfWAeCoWl5dNW4sdOndQN3ObtuB2z7TcL05kFhIow+xH0QQ8kdn4fJuzQhJyjpWQ==` | Container definition exists. The Git tag v0.3.0 has a different internal package version; use the npm artifact for the 0.3.0 case. GitHub-backed tool use needs an approved test account/token and egress policy; none is configured. |
| DesktopCommanderMCP | CVE-2026-10691, CVE-2026-10690, CVE-2025-11491, CVE-2025-11490, CVE-2025-11489; affected 0.2.12 and 0.2.37 control | `cve/desktopcommander/source/npm-0.2.12/package`, `source/git-v0.2.37` | Exact npm 0.2.12 package; npm registry integrity `sha512-d+H9L5BJrjTSvn/tSxW/3lfM+YsKbJa6TuSxOQAudI3hhCf318DQgcgwwjY8rRdjrMSZHqdee3zV66Hm8ukspQ==`; Git tag `v0.2.37` | Container definitions exist. The service is confined to its container workspace; build and runtime verification remain outstanding. |
| Dive | CVE-2025-66580; `<0.11.1` | `cve/dive/source` | Git tag `v0.11.0`, commit `9d75cb73cab3d26ce7a10f5f437d438d6e8ea1b2`; included `mcp-host` submodule commit `f88383f13723f2e3503890d36c6d9b6d124ee1f5` | Electron desktop MCP host, not a standalone network server. Source is available for source scanning; packaging a desktop runtime needs a separate design. |
| 5ire | CVE-2025-68669 and CVE-2026-22793; `<=0.15.2` / `<0.15.3` | `cve/fiveire/source` | Git tag `v0.15.2`, commit `c40d05a2b546094789fc727daa5383bb15034442` | Electron desktop MCP host, not a standalone network server. Upstream `package.json` reports 0.15.0 while the selected tag is v0.15.2; preserve that metadata discrepancy when describing the test. |
| godot-mcp | CVE-2026-25546; `<0.1.1` | `cve/godot-mcp/source` | Vulnerable parent commit `90b907a472e343eb3807a49cb13f82e4c7b12731` of fix `21c785d923cfdb471ea60323c13807d62dfecc5a`; package version 0.1.0 | Stdio server that controls the Godot desktop/game engine. Source is present; a runtime target needs a deliberately isolated Godot engine and disposable project. |
| MCP Salesforce Connector | CVE-2026-25650; vulnerable `<0.1.10` | `cve/mcp-salesforce/source` | Git tag `v0.1.9`, commit `2df83f27686a160a77305c4945b4278d808a502d` | Stdio server tied to Salesforce authentication and data. Source is present; no credentials or live Salesforce connection are configured. |
| MCP Atlassian | CVE-2026-27825, CVE-2026-77271, CVE-2026-77269, CVE-2026-77262, CVE-2026-77260 | `cve/mcp-atlassian/source` | Git tag `v0.16.0`, commit `d59c4e2ba3eaa1084782aabbbecd11d85b67d90c` | Opt-in Compose profile uses the locked dependencies and restores the pinned release string in the package's no-Git fallback metadata. It sets `ATLASSIAN_OAUTH_ENABLE=true` in minimal/header mode so upstream advertises its MCP tools without a bundled tenant or credentials. Actual tool calls still require per-request auth and a Jira/Confluence test backend; neither is included. The first workbook row has an affected/fixed-version inconsistency; see `TARGET_MATRIX.md`. The GitHub advisory lists `<0.17.0` as affected and `0.17.0` as patched for CVE-2026-27825; v0.16.0 is affected. |
| MCP Ruby SDK | CVE-2026-33946; `<0.9.2` | `cve/ruby-sdk/source` | Git tag `v0.9.1`, commit `3b1fc72fb50dfe3685e5d5387820b86d25f60e94`; gemspec version is 0.9.1 | SDK/library, not itself a benchmark application. Upstream includes example servers, but a vulnerable-server fixture still needs to be selected and packaged before runtime scanning. |
| Azure Data Explorer MCP | CVE-2026-33980; `<=1.1.0` | `cve/adx-mcp/source` | Vulnerable parent commit `48b29339522c5a53dff1d193b29f6cd778eae5ac` of fix `0abe0ee55279e111281076393e5e966335fffd30`; project version 1.1.0 | HTTP transport is supported, but tool execution requires an ADX cluster and Azure credentials. Source is present; no cloud access is configured. |
| MCP Server Kubernetes | CVE-2026-39884; `<3.5.0` | `cve/mcp-server-kubernetes/source` | Git tag `3.4.0`, commit `51df12dd9914e8382bd43f4268bdec660c05d1d0`; package version 3.4.0 | Server can use Streamable HTTP, but actions require a Kubernetes API. Source is present; a disposable in-range cluster and restricted service account are required before runtime integration. |
| Context7 | CVE-2026-75130; ground truth currently says affected through `2.1.2` | `cve/context7/source` | npm workspace package `@upstash/context7-mcp@2.2.0`, commit `5d284f215471c341e0e3d9bb4f9c24bb1345ada1` | Upstream's [ContextCrush disclosure](https://context7.vercel.app/guides/contextcrush) says the vulnerability was in hosted-server Custom Rules behavior, fixed on 2026-02-23, and not tied to the npm client version. Do not treat 2.1.2 or 2.2.0 as a validated vulnerable/fixed package boundary. This pinned client source does not include the private backend or a pre-fix fixture, and the local target cannot reach the external service. |

### Workbook version note

The workbook row for CVE-2026-27825 lists 0.17.0 as both the affected and fixed version. The upstream advisory describes versions below 0.17.0 as affected and 0.17.0 as patched. The selected v0.16.0 source is below 0.17.0. Keep the workbook as the approved record and call out the discrepancy rather than silently rewriting it.

The npm 0.3.0 GitHub Kanban registry artifact is the selected MCPZoo case source. Its corresponding Git tag is retained for source history, but its internal package version differs from the npm artifact version, so the Git tag alone should not be used to label the 0.3.0 case.

## Proposed clean controls

These four products are candidates in `Possible_Servers.docx`, not part of the 40 finalized mapped cases. The snapshots below are retained for later integration decisions.

| Product | Source path | Snapshot | Runtime requirement / status |
|---|---|---|---|
| Karakeep MCP | `clean/karakeep/source` | commit `28ae67526755479b13a91ac89d34eb711638841b` | MCP package is part of a larger Karakeep application and needs a Karakeep backend plus API key. Source included; no standalone service definition. |
| Phoenix | `clean/phoenix/source` | commit `14f991a478ec7ceba870ab96d2b4633ae8fb52ce` | Opt-in Compose profile builds the application from this source and includes a disposable PostgreSQL service. Endpoint is `http://127.0.0.1:19403/mcp`. Build/start and fixture-data checks remain outstanding; it is still only a proposed clean control. |
| GhidraMCP | `clean/ghidramcp/source` | commit `1e980252087b2479a21b9ca6d82d5829538651a7` | Requires Ghidra and its extension/plugin to provide the analysis backend. Source included; no Ghidra runtime installed. |
| Notion MCP server | `clean/notion-mcp-server/source` | commit `cf16e5c20bfbfb98ecec1227f210ef0ae3abebe5`; package version 2.6.1 | Requires a Notion API token and remote Notion access. Upstream notes that this server is no longer actively maintained. Source included; no token or external connection configured. |

## Reproducibility boundaries

- Git snapshots are exported without `.git` metadata; the commit/tag above identifies the exact upstream revision.
- Registry packages are kept in their versioned directories. Their package metadata and registry hashes identify the published artifact.
- A source snapshot is not a built image. Image builds, startup, health, MCP initialization, and tool behavior must each be recorded separately when performed.
- Runtime targets stay on the Compose `lab` network and are reached through the localhost-only gateway. Do not add real credentials or host kubeconfigs to this repository.
