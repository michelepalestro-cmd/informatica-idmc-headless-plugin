---
description: Switch Claude Desktop between IDMC orgs (MCP config + saved OAuth tokens), list orgs, or add a new org
argument-hint: "[org-name | --add | --list]"
---

Use the idmc-mp skill. Tool: `${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py` (standard-library Python; port of
the IDMC Org Switcher by Errick Coughlin). Profiles and token snapshots live OUTSIDE the plugin in
`~/.idmc_toolkit/org-switcher/` (override: `IDMC_ORG_SWITCHER_HOME`).

1. Argument `$ARGUMENTS`:
   - empty or `--list`: run `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py" --list` (names and
     descriptions only, `*` = active in `claude_desktop_config.json`). Never print passwords or client IDs in full.
   - `--add`: the wizard is interactive. Tell the user to run it themselves:
     `! python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py" --add`. It lists the org's MCP servers from
     the registry, has them pick up to 20 (the OAuth client limit), prints the redirect URIs to register on a **Public**
     OAuth2 client (Authorization Code + PKCE), then asks for the Client ID. The password prompt is hidden.
   - an org name: confirm first that switching **restarts Claude Desktop**, then run
     `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch_org.py" <org-name>`. The first visit to an org opens
     one browser login; later switches restore saved tokens silently.
2. `AUTHZ_014 invalid_request` at login = a redirect URI is missing or mistyped on the OAuth client.
3. Claude Desktop itself reaches each MCP server through `npx mcp-remote` (the config entries the wizard writes), so
   Claude Desktop needs Node.js; the plugin does not.
4. After a switch, offer `/informatica-idmc-headless:connect` to prove which org the REST login points to (that login
   file is separate).
