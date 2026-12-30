---
name: idmc-claire-mcp
description: "Use for Informatica IDMC CLAIRE GPT and managed MCP servers: turn the org's MCP servers into Claude Code tools (/informatica-idmc-headless:connect-mcp and the plugin's read-only-by-default MCP bridge), list and call the org's MCP servers, MCP OAuth clients, agent-style async orchestration and custom shims, CLAIRE prompting patterns, and choosing MCP vs REST. Also for connecting Claude or other AI agents to Informatica, and Informatica's own Claude plugin."
---

# IDMC co-pilot: CLAIRE and MCP servers

Part of the **informatica-idmc-headless** plugin (the IDMC co-pilot). Paths are relative to the plugin root, `${CLAUDE_PLUGIN_ROOT}`
(two folders above this skill's folder). Use `python3` (on Windows `python` or `py`).

## Ground rules (from the core `informatica-idmc-headless` skill; they always apply)
- **Lessons first (OKF).** Before any call or design choice, look the step or error up in the lesson bundle:
  `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" search "<thing or error>" --domain claire-mcp`
  (drop `--domain` to search every area). Hits are lessons (`L-...`) and guides, cheat sheets and blueprints (`G:...`); open the best hit with `okf.py get <id>`. Each hit shows its trust tier
  (unverified / machine-confirmed / human-reviewed) and freshness: prefer fresh, current lessons; a STALE one is a lead,
  not a fact, so re-probe it in this org and record the proof with `okf.py verify <id> --evidence "<what you saw>"`.
  The search also covers the user's own lessons (`~/.idmc_toolkit/okf-local/`, and older `lessons-local.jsonl`).
  Then the area's `knowledge/11-mcp-claire/lessons.md`.
- **Prove the org first.** `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/check_login.py"` (one login attempt per run: retries
  lock the account). Take every host from `products[].baseApiUrl`; never hand-build a pod URL.
- **The user's systems are the right systems.** Never steer to another technology; ask if none is named.
- **Never say "not possible"** before the workaround ladder in
  `knowledge/00-start-here/08-new-pipeline-milestones-any-source-any-target.md` is worked in this org.
- **Writes are dry runs** until the org guard passes (`--execute --expect-org <orgIdV3>`); say what will change first.
- **Evidence, not claims:** finish with ids, row counts, job states or the API answer that proves the result
  (`knowledge/14-working-with-claude/02-evidence-discipline.md`).

## What users ask for
- Connect Claude to the org's managed MCP servers and call them.
- Decide whether a task should go through MCP or REST.
- "Is there an official plugin, MCP server or CLI for IDMC?" and "is this community tool safe to use?"
- Use CLAIRE GPT well.

## How to work
Asked "does it support OAuth 2.1?": answer from the cheat sheet `knowledge/11-mcp-claire/README.md` ("Does it support OAuth 2.1?"):
the plugin's bridge uses OAuth 2.0 client credentials; OAuth 2.1 public clients are the route for
interactive clients (`02-mcp-auth-oauth-clients.md` §6.1), proven end to end on 2026-12-15 (L-MCP-162, test: `toolkit/lib/idmc_oauth21_e2e.py`). Claim only what that run shows; the bridge itself uses client credentials.
0. To give Claude the org's servers as its own tools, run `/informatica-idmc-headless:connect-mcp`: a scoped OAuth client in
   `~/.idmc_toolkit/mcp_client.env`, read by the plugin's bridge (`toolkit/lib/idmc_mcp_bridge.py`, read-only unless
   the client allows writes). The tools are `mcp__plugin_informatica-idmc-headless_idmc__<server>_<tool>`; `idmc_mcp_status` says what
   is connected. Without it, use `toolkit/lib/idmc_mcp.py` directly.
1. For the vendor's current catalog, read the public registry (no login, doc 01 §1a); then list the org's MCP registry
   and auth (docs 01-02) with `toolkit/lib/idmc_mcp.py`.
2. Pick MCP or REST per doc 05; MCP never replaces the Secure Agent.
3. Long-running work: the async orchestration pattern (doc 04).
4. When you describe coverage, say which servers were called live and which are only listed or documented (the root
   README's table, L-MCP-131). Before relying on an untested server, make one read-only `tools/call` and show its answer.

## Read (in this order when unsure)
| Need | File |
|---|---|
| **Start here:** the cheat sheet (what works, what doesn't, fastest path, traps) | `knowledge/11-mcp-claire/README.md` |
| Managed MCP servers: catalog and access | `knowledge/11-mcp-claire/01-managed-mcp-servers-catalog-access.md` |
| MCP auth and OAuth clients | `knowledge/11-mcp-claire/02-mcp-auth-oauth-clients.md` |
| CLAIRE GPT prompting | `knowledge/11-mcp-claire/03-claire-gpt-prompting-rules-patterns.md` |
| Agent-style MCP and shims | `knowledge/11-mcp-claire/04-agent-style-mcp-async-orchestration-custom-shims.md` |
| MCP vs REST | `knowledge/11-mcp-claire/05-mcp-vs-rest-when-to-use-which.md` |
| CLAIRE GPT use cases, ranked by impact | `knowledge/11-mcp-claire/06-claire-gpt-use-cases-ranked-for-retail.md` |
| Vendor Claude plugin, MCP registries, community CLIs and MCP servers | `knowledge/11-mcp-claire/07-ecosystem-plugins-registries-community-tools.md` |
| Someone else's public code for a route or pattern | `knowledge/reference/community-code-index.md` |
| MCP servers, actions and calls | `knowledge/11-mcp-claire/README.md` |
| Connect the servers as Claude Code tools, step by step | `commands/connect-mcp.md` (`/informatica-idmc-headless:connect-mcp`) |

## Tools (`--help` on each)
- `toolkit/lib/idmc_mcp.py`: managed MCP servers: `servers`, `clients`, `client-create` (`--env-out`, default
  `~/.idmc_toolkit/mcp_client.env`; `--allow-writes`), `client-delete`, `tools`, `call`
- `toolkit/lib/idmc_mcp_bridge.py`: the plugin's MCP server; `--check` shows what it would offer

## When you learn something
Save it as a generic OKF lesson (no org ids, hosts, people or secrets) on this machine:
`python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" save --domain claire-mcp --kind GOTCHA --title "..." --text "..." --evidence "..."`,
or run `/informatica-idmc-headless:save-lesson`. It lands in `~/.idmc_toolkit/okf-local/`; never write inside the plugin folder.
