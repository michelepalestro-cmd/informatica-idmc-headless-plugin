---
type: "IDMC Cheat Sheet"
title: "MCP servers and CLAIRE: cheat sheet"
description: "Driving IDMC through Informatica's managed MCP servers, your own MCP shims or gateways, and CLAIRE GPT; applies whenever a user wants an agent, Claude or a chat to read, run or change IDMC through MCP, or asks \"MCP or REST?\"."
tags: ["claire-mcp", "cheat-sheet"]
x-idmc-id: "G:11-mcp-claire/00-cheat-sheet"
x-idmc-source: "knowledge/11-mcp-claire/README.md"
generated: {"by": "idmc-mp/kb", "at": "2026-12-15"}
sources: [{"id": "source", "resource": "knowledge/11-mcp-claire/README.md", "title": "Source document (edit this, then rebuild)"}]
stale_after: "2027-04-14"
---

# MCP servers and CLAIRE: cheat sheet

Driving IDMC through Informatica's managed MCP servers, your own MCP shims or gateways, and CLAIRE GPT; applies whenever a
user wants an agent, Claude or a chat to read, run or change IDMC through MCP, or asks "MCP or REST?".

**Start with:** `python3 toolkit/lib/idmc_mcp.py servers --tools` (skill `idmc-claire-mcp`), then open
[01 Managed MCP Servers](../../../11-mcp-claire/01-managed-mcp-servers-catalog-access.md). Prove the org first (`toolkit/check_login.py`).

## Does it support OAuth 2.1? Which credential do I use?

Short answer: **yes. OAuth 2.1 (authorization code + PKCE S256, public client, no secret) is proven end to end against a live org
(2026-12-15, L-MCP-162).** The plugin's own bridge still uses OAuth 2.0 client credentials, because it runs unattended.

| You are... | Use | Plugin support | Evidence |
|---|---|---|---|
| A daemon, gateway, CI job, or Claude Code through this plugin | OAuth **2.0** client credentials (client id + secret, bearer token, `accessTimeout` 5-1440 min) | yes: `/informatica-idmc-headless:connect-mcp`, `toolkit/lib/idmc_mcp.py client-create`, the bridge | proven (L-MCP-018, L-MCP-020) |
| A person in Claude Desktop / Cowork or any human-in-the-loop MCP client | OAuth **2.1** public client: authorization code + PKCE S256, per-user sign-in, token about 1 h plus refresh token; scopes `mcp:tools:read/write/execute` | the client can be created headless and the whole flow is tested by `toolkit/lib/idmc_oauth21_e2e.py`; the bridge does not do an interactive sign-in | **proven 2026-12-15** (L-MCP-162, L-MCP-163); the Claude Desktop connector UI steps stay documented (L-MCP-123) |
| An org on SAML SSO with an external IdP | OAuth federated (IdP JWT) | no | documented only |

What the run proved (one org, Catalog Discovery server, read scope): the server answers 401 with discovery metadata; an
Authorization Code client is created over REST (HTTP 201, no secret); the IDMC sign-in returns a code to the registered redirect
URI; the code is exchanged with the PKCE verifier and no secret (the token request must repeat `resource=<server URL>`); `initialize`
and `tools/list` answer 200 with the bearer token and 401 without it; the refresh grant works; a wrong verifier and a replayed
code are refused (a replay also revokes that code's refresh token). Repeat it in your org: `python3 toolkit/lib/idmc_oauth21_e2e.py`
(dry run) then `--execute --expect-org <orgIdV3>` (needs `pip install playwright`; it creates a throwaway client and deletes it).

Setup steps, the callback URL and prerequisites: [02 MCP Auth](../../../11-mcp-claire/02-mcp-auth-oauth-clients.md) §1 and §6.1. In Claude Code the
vendor plugin ships its server URLs empty (L-MCP-135), so use `/informatica-idmc-headless:connect-mcp` instead.

## What works (headless)

| Task | How (exact route / tool / command) | Lesson |
|---|---|---|
| Vendor catalog, no login | `GET https://hdm.<domain>.informaticacloud.com/mcp-registry/v0.1/servers?limit=100` (23 servers, Oct 2026 release) | L-MCP-132 |
| The org's own servers | `GET https://hdm.<domain>.../a2e-mcp-asset-mgmt-svc/api/v1/mcp-servers?type=MANAGED` + `IDS-SESSION-ID`; then `tools/list` per `serverEndpointUrl` (`idmc_mcp.py servers --tools`) | L-MCP-001, L-MCP-029 |
| Call any server | POST JSON-RPC `initialize` (protocol 2025-06-18) -> keep `Mcp-Session-Id` -> `notifications/initialized` -> `tools/list` / `tools/call`; parse SSE `data:` lines | L-MCP-028 |
| OAuth client for a daemon | `POST .../a2e-mcp-asset-mgmt-svc/api/v1/oauth2clients` `{providerType:"IDMC_MCP", credentials, accessTimeout, enabled, mcpServers[...]}` -> 201 `clientId`, `clientSecret` (`idmc_mcp.py client-create --env-out PATH`) | L-MCP-018 |
| Token | `POST https://<domain>.informaticacloud.com/authz-service/oauth/token` `grant_type=client_credentials` (Basic auth); call servers with `Authorization: Bearer` | L-MCP-018, L-MCP-020 |
| JWT for shims | `GET .../identity-service/api/v1/jwt/Token?client_id=idmc_api&nonce=<uuid>` + `IDS-SESSION-ID`; JWT 30 min, session ~8 h: cache both | L-MCP-024 |
| Connections create / update / test | `connectionmanagement` (its test passed where a v2 POST test gave APP_21000) | L-MCP-002, L-MCP-049 |
| Services and connectors on a runtime | `secureagentmanagement.update_runtime_environment_selections` (rolls engines: minutes) | L-MCP-002 |
| Run / monitor / stop deployed tasks | `jobmanagement` `run_*`, `get_*_status`, stop (CDI jobs only, not CAI instances) | L-MCP-002, L-MCP-004 |
| Export / import definitions | `diassetpromotion` (REST is better for package editing) | L-MCP-049 |
| Glossary, classification writes | `cdgccatalogenrichment`; REST for scripted, idempotent curation | L-MCP-002, L-MCP-049 |
| Lineage read, fuzzy customer match | `get_asset_details` (`id`, `scheme`); `searchcustomer.search_master_record` | L-MCP-004, L-MCP-007 |
| CLAIRE GPT questions headless | `datamanagementorchestrator.orchestrate`, `dataexplorationagent.data_explore` (needs `name`, `external_id`): same answers as the UI in 28-80 s | L-MCP-111, L-MCP-119 |
| File profiling and cleansing | `dataqualityagent` (`request_upload_url` + skill; retry a 409 PUT with a fresh URL) | L-MCP-049, L-MCP-112 |
| Wire into Claude Code | `/informatica-idmc-headless:connect-mcp`: a scoped OAuth client in `~/.idmc_toolkit/mcp_client.env`, served by the plugin's bridge (`toolkit/lib/idmc_mcp_bridge.py`, read-only by default) as `mcp__plugin_informatica-idmc-headless_idmc__*` tools; for your own shim, `claude mcp add <name> -s user -- <python> -u <shim.py>` | L-MCP-041 |

## What doesn't work, and the workaround

| Wall | Workaround | Lesson |
|---|---|---|
| No MCP verb authors a CDI mapping, deploys DBMI or publishes CAI | REST: package synthesis + v3 import; `task/deploy` + `job/start` on `<pod>-ing`; `POST <pod>-cai/active-bpel/asset/v1/publish` | L-MCP-003, L-MCP-130 |
| MCP cannot reach a private DB only an agent reaches | Keep the Secure Agent; MCP is a calling convention, not a network position | L-MCP-006 |
| `GET /public/core/v3/mcpServers` 404 / v3 census count 0 | Not the registry and not proof of absence: use the `hdm` registry route | L-MCP-001, L-MCP-011 |
| External MCP tool connections on a newer org | Retired outside private preview: your own agent + one aggregating gateway over vendor and own servers | L-MCP-081, L-MCP-082 |
| CLAIRE GPT has no public chat API; it never calls MCP tools or changes data | Agent MCP routes for questions; your automation executes the rules CLAIRE authors | L-MCP-051, L-MCP-089 |
| "Query the data" on PostgreSQL: "not supported" | Documented sources only (BigQuery, Snowflake, Redshift, Databricks, SQL Server, Oracle, Synapse); needs the Data Gateway on an agent | L-MCP-114, L-MCP-060 |
| Every generated SQL ends in `LIMIT 100`, no warning | Ask counts, aggregates or top-N <= 100; full extracts: take SQL from Show Code, run it elsewhere | L-MCP-114 |
| Data profiling, DQ dictionaries have no MCP tool | REST only | L-MCP-049 |
| CLAIRE orchestrator MCP lists 0 tools | Local config points at another org: print identity URL, user, org; use the managed `orchestrate` | L-MCP-033 |

## Fastest safe path

1. Prove the org (`toolkit/check_login.py`). Read-back: the printed org id matches the user's.
2. Read the public registry, then the org registry with tools. Read-back: server list with `context` and tool counts; mark
   each server called-live vs registry-only and quote tools as a range (L-MCP-131).
3. Pick MCP or REST per capability ([05](../../../11-mcp-claire/05-mcp-vs-rest-when-to-use-which.md) §3). Read-back: the chosen tool exists in
   `tools/list`.
4. For unattended callers, create a scoped OAuth client (dry run, then `--execute --expect-org <orgIdV3>`), secret to a
   0600 file, `accessTimeout` 1440 if it is a daemon (L-MCP-019, L-MCP-020). Read-back: the client in `clients`.
5. Make one read-only `tools/call`. Read-back: a real payload (unwrap up to three nested envelopes, L-MCP-030).
6. Agent-style tools: submit, poll `get_skill_execution_updates` from cursor `"0"` until `has_more=false`; answer a
   `HUMAN_PROBE` in the same conversation (L-MCP-044, L-MCP-112). Read-back: status SUCCESS / PARTIAL_SUCCESS / FAILED.
7. Any write tool: `--execute --expect-org`, then read the object back over REST (connection test, v3 objects).
8. Budget the backing services, not the MCP line (L-MCP-026).

## Top traps

- 400 `IDS_085` -> valid credential on the wrong domain or pod -> fix the host, do not reset the password (L-MCP-025).
- 401 on one server -> each server holds its own session -> it says nothing about the others (L-MCP-025).
- Shim `KeyError 'userInfo'` -> the login failed -> surface the code, stop after one rejected login (L-MCP-032).
- OAuth secret shown once -> write it straight to a 0600 file, recreate the client on any leak (L-MCP-019).
- Gateway dies after 5 min -> `accessTimeout` is minutes (5-1440) -> raise it; recreate the client when its creator's
  password rotates (L-MCP-020, L-MCP-021).
- CLAIRE agent loses context -> never invent `conversation_id`, pass the returned one; `working` takes no arguments
  (L-MCP-036, L-MCP-037).
- Proxied call hangs forever on an upstream 500 -> set a client timeout; ~26 s per call -> cache each proxy's tool
  inventory (L-MCP-084, L-MCP-083).
- "MCP is free" -> the backing CDGC/CDI/MDM calls bill IPUs; CLAIRE GPT is 50 IPU per 1,000 queries (L-MCP-026, L-MCP-116).
- Typing while "Publish Rules / Don't Publish Rules" shows -> CLAIRE publishes the rule -> click Don't Publish + Send
  first; audit `RULE_SPECIFICATION` objects (L-MCP-096).
- CLAIRE prompt never sent / table not found -> no `@`, no `dataset.table`: name platform, object type, bare name; one new
  conversation per question; re-ask after ~6 min hang (L-MCP-055, L-MCP-056, L-MCP-110).
- Gateway-only BigQuery connection fails the v2 test (APP_105060) yet serves queries -> prove with a data query and the
  gateway log, label it so nobody re-keys it (L-MCP-127, L-MCP-125).
- `search_assets` zero hits -> `filterSpec.types` is stripped, KEYWORD is token by token, NL drops filters: retry
  filter-free first (L-MCP-140, L-MCP-141, L-MCP-142).
- Third-party shim -> check for disabled TLS verification and which org it points at before wiring (L-MCP-124, L-MCP-137).

## Go deeper

- [01 Managed MCP Servers](../../../11-mcp-claire/01-managed-mcp-servers-catalog-access.md): registries, every server's can/cannot, composite servers, privileges.
- [02 MCP Auth & OAuth Clients](../../../11-mcp-claire/02-mcp-auth-oauth-clients.md): session, JWT, OAuth client credentials, OAuth 2.1 public clients, rotation.
- [03 CLAIRE GPT Prompting](../../../11-mcp-claire/03-claire-gpt-prompting-rules-patterns.md): prompt rules, shapes that pass, "Query the data", what CLAIRE persists.
- [04 Agent-Style MCP & Shims](../../../11-mcp-claire/04-agent-style-mcp-async-orchestration-custom-shims.md): async contracts, sentinels, shims, gateways, Claude Code wiring.
- [05 MCP vs REST](../../../11-mcp-claire/05-mcp-vs-rest-when-to-use-which.md): capability-by-capability table and decision rules.
- [06 CLAIRE Use Cases Ranked](../../../11-mcp-claire/06-claire-gpt-use-cases-ranked-for-retail.md): what to demo, reliability tiers, a 15-minute storyline.
- [07 Ecosystem](../../../11-mcp-claire/07-ecosystem-plugins-registries-community-tools.md): the vendor Claude plugin, registries, community tools and their risks.
- [Lessons: CLAIRE & MCP](../../../11-mcp-claire/lessons.md) (L-MCP-*; skip the superseded section).

# Lessons cited

* [L-MCP-001](../../lessons/claire-mcp/L-MCP-001.md)
* [L-MCP-002](../../lessons/claire-mcp/L-MCP-002.md)
* [L-MCP-003](../../lessons/claire-mcp/L-MCP-003.md)
* [L-MCP-004](../../lessons/claire-mcp/L-MCP-004.md)
* [L-MCP-006](../../lessons/claire-mcp/L-MCP-006.md)
* [L-MCP-007](../../lessons/claire-mcp/L-MCP-007.md)
* [L-MCP-011](../../lessons/claire-mcp/L-MCP-011.md)
* [L-MCP-018](../../lessons/claire-mcp/L-MCP-018.md)
* [L-MCP-019](../../lessons/claire-mcp/L-MCP-019.md)
* [L-MCP-020](../../lessons/claire-mcp/L-MCP-020.md)
* [L-MCP-021](../../lessons/claire-mcp/L-MCP-021.md)
* [L-MCP-024](../../lessons/claire-mcp/L-MCP-024.md)
* [L-MCP-025](../../lessons/claire-mcp/L-MCP-025.md)
* [L-MCP-026](../../lessons/claire-mcp/L-MCP-026.md)
* [L-MCP-028](../../lessons/claire-mcp/L-MCP-028.md)
* [L-MCP-029](../../lessons/claire-mcp/L-MCP-029.md)
* [L-MCP-030](../../lessons/claire-mcp/L-MCP-030.md)
* [L-MCP-032](../../lessons/claire-mcp/L-MCP-032.md)
* [L-MCP-033](../../lessons/claire-mcp/L-MCP-033.md)
* [L-MCP-036](../../lessons/claire-mcp/L-MCP-036.md)
* [L-MCP-037](../../lessons/claire-mcp/L-MCP-037.md)
* [L-MCP-041](../../lessons/claire-mcp/L-MCP-041.md)
* [L-MCP-044](../../lessons/claire-mcp/L-MCP-044.md)
* [L-MCP-049](../../lessons/claire-mcp/L-MCP-049.md)
* [L-MCP-051](../../lessons/claire-mcp/L-MCP-051.md)
* [L-MCP-055](../../lessons/claire-mcp/L-MCP-055.md)
* [L-MCP-056](../../lessons/claire-mcp/L-MCP-056.md)
* [L-MCP-060](../../lessons/claire-mcp/L-MCP-060.md)
* [L-MCP-081](../../lessons/claire-mcp/L-MCP-081.md)
* [L-MCP-082](../../lessons/claire-mcp/L-MCP-082.md)
* [L-MCP-083](../../lessons/claire-mcp/L-MCP-083.md)
* [L-MCP-084](../../lessons/claire-mcp/L-MCP-084.md)
* [L-MCP-089](../../lessons/claire-mcp/L-MCP-089.md)
* [L-MCP-096](../../lessons/claire-mcp/L-MCP-096.md)
* [L-MCP-110](../../lessons/claire-mcp/L-MCP-110.md)
* [L-MCP-111](../../lessons/claire-mcp/L-MCP-111.md)
* [L-MCP-112](../../lessons/claire-mcp/L-MCP-112.md)
* [L-MCP-114](../../lessons/claire-mcp/L-MCP-114.md)
* [L-MCP-116](../../lessons/claire-mcp/L-MCP-116.md)
* [L-MCP-119](../../lessons/claire-mcp/L-MCP-119.md)
* [L-MCP-123](../../lessons/claire-mcp/L-MCP-123.md)
* [L-MCP-124](../../lessons/claire-mcp/L-MCP-124.md)
* [L-MCP-125](../../lessons/claire-mcp/L-MCP-125.md)
* [L-MCP-127](../../lessons/claire-mcp/L-MCP-127.md)
* [L-MCP-130](../../lessons/claire-mcp/L-MCP-130.md)
* [L-MCP-131](../../lessons/claire-mcp/L-MCP-131.md)
* [L-MCP-132](../../lessons/claire-mcp/L-MCP-132.md)
* [L-MCP-135](../../lessons/claire-mcp/L-MCP-135.md)
* [L-MCP-137](../../lessons/claire-mcp/L-MCP-137.md)
* [L-MCP-140](../../lessons/claire-mcp/L-MCP-140.md)
* [L-MCP-141](../../lessons/claire-mcp/L-MCP-141.md)
* [L-MCP-142](../../lessons/claire-mcp/L-MCP-142.md)
* [L-MCP-162](../../lessons/claire-mcp/L-MCP-162.md)
* [L-MCP-163](../../lessons/claire-mcp/L-MCP-163.md)
