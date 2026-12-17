# IDMC Org Switcher for Claude Desktop (Python, no Node.js)

Switches Claude Desktop between IDMC orgs. After the first sign-in per org, switching back needs no browser.
Python port and redesign of the [IDMC Org Switcher](https://github.com/errcoughsf/idmc-org-switcher) by Errick Coughlin,
bundled with his permission. In Claude Code: `/informatica-idmc-headless:switch-org`.

## How it works

- Claude Desktop gets **one** MCP entry, `idmc`, that runs this plugin's Python bridge
  (`toolkit/lib/idmc_mcp_bridge.py`). The bridge serves all of the org's managed MCP servers as tools.
- The bridge signs in with a **Public** OAuth client (Authorization Code + PKCE, no secret) on one local port, so the
  client needs **one redirect URI**, and there is no 20-server limit.
- Each org keeps its own client file and tokens in `~/.idmc_toolkit/org-switcher/orgs/<org>/` (0600). Switching
  rewrites the `idmc` entry to point at that org and restarts Claude Desktop; expired tokens refresh silently.
- Other MCP entries in `claude_desktop_config.json` are kept. Entries written by the old Node.js version
  (`npx mcp-remote`) are removed. The file is backed up first (`.bak.<timestamp>`).
- Read-only by default: tools that change the org appear only if the profile has `"allow_writes": true`.
- Windows and macOS (macOS untested). Needs Python 3.8+ only.

## Setup (once per org)

```
python3 switch_org.py --add
```

1. Enter the IDMC host (for example `dmp-us.informaticacloud.com`). The wizard reads the MCP registry and lists the
   servers; pick the ones you want (Enter = all).
2. It prints one redirect URI, `http://127.0.0.1:<port>/oauth/callback`. In IDMC go to **Administrator > OAuth2
   Clients > New**: type **Public**, grant **Authorization Code**, PKCE on, the same servers, that redirect URI. Save and
   paste the **Client ID** back into the wizard.
3. Name the profile; choose whether to offer write tools; optionally give a user and password for the CLAIRE agent
   tool (the password prompt is hidden).

## Use

```
python3 switch_org.py my-org        # switch (first time: browser sign-in per server, then restart)
python3 switch_org.py --list        # orgs, * = active, signed in or not
python3 switch_org.py --login       # sign in again to the active org (or --login <org>)
python3 switch_org.py               # menu
```

Or double-click `switch-org.bat` (Windows) / run `./switch-org.sh` (macOS).

`AUTHZ_014 invalid_request` at sign-in means the redirect URI on the OAuth client is missing or mistyped.
After a plugin update, run the switch once more so the `idmc` entry points at the new plugin folder.

## Tests

`python3 test_switch_org.py` runs unit, file, a full sign-in against a fake local IDMC, and live registry checks
(`ORG_SWITCHER_OFFLINE=1` skips the live ones).
