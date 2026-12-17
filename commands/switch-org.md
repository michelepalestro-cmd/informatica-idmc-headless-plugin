---
description: Switch Claude Desktop between IDMC orgs (one Python MCP bridge, saved sign-in per org), list orgs, sign in, or add an org
argument-hint: "[org-name | --add | --list | --login [org]]"
---

Use the idmc-mp skill. Tool: `${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py` (standard-library Python, no
Node.js; Python port and redesign of the IDMC Org Switcher by Errick Coughlin). Profiles and per-org sign-ins live OUTSIDE
the plugin in `~/.idmc_toolkit/org-switcher/` (override: `IDMC_ORG_SWITCHER_HOME`).

1. Argument `$ARGUMENTS`:
   - empty or `--list`: run `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py" --list`. Never print
     passwords or client IDs in full.
   - `--add`: interactive. Tell the user to run `! python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py" --add`.
     It lists the org's MCP servers from the registry, prints ONE redirect URI to register on a **Public** OAuth2 client
     (Authorization Code + PKCE, the same servers), then asks for the Client ID.
   - `--login [org]`: opens the browser to sign in to each server; tell the user before running it.
   - an org name: confirm first that switching **restarts Claude Desktop**, then run
     `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py" <org-name>`. The first visit signs in through the
     browser; later switches use the saved sign-in.
2. `AUTHZ_014 invalid_request` = the redirect URI is missing or mistyped on the OAuth client.
3. Claude Desktop then has one MCP entry, `idmc` (the plugin's Python bridge, read-only unless the profile allows
   writes); call its `idmc_mcp_status` tool to see the servers and tool counts.
4. After a switch, offer `/informatica-idmc-headless:connect` to prove which org the REST login points to (that login
   file is separate).
