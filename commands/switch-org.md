---
description: Switch Claude between IDMC orgs (MCP config + saved OAuth tokens), list orgs, or add a new org
argument-hint: "[org-name | --add | --list]"
---

Use the idmc-mp skill. Tool: `${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch-org.js` (Node.js 18+; by Errick Coughlin).
Profiles and token snapshots live OUTSIDE the plugin in `~/.idmc_toolkit/org-switcher/` (override: `IDMC_ORG_SWITCHER_HOME`).

1. Check `node --version`. If missing or < 18, tell the user to install Node.js 18+ and stop.
2. Argument `$ARGUMENTS`:
   - empty or `--list`: read `~/.idmc_toolkit/org-switcher/org-profiles.json` and list profile names + descriptions
     (never print passwords or client IDs in full), and say which one is active in `claude_desktop_config.json`.
   - `--add`: the wizard is interactive. Tell the user to run it themselves:
     `! node "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch-org.js" --add`. It lists the org's MCP servers from the
     registry, has them pick up to 20 (the OAuth client limit), prints the redirect URIs to register on a **Public**
     OAuth2 client (Authorization Code + PKCE), then asks for the Client ID.
   - an org name: confirm first that switching **restarts Claude Desktop**, then run
     `node "${CLAUDE_PLUGIN_ROOT}/toolkit/org-switcher/switch-org.js" <org-name>`. The first visit to an org opens one
     browser login; later switches restore saved tokens silently.
3. `AUTHZ_014 invalid_request` at login = a redirect URI is missing or mistyped on the OAuth client.
4. After a switch, offer `/informatica-idmc-headless:connect` to prove which org the REST login points to (that login file is separate).
