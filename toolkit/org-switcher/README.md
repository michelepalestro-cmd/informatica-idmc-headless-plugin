# IDMC Org Switcher for Claude Desktop

> Bundled in the IDMC MP plugin with permission from the author, Errick Coughlin ([errcoughsf/idmc-org-switcher](https://github.com/errcoughsf/idmc-org-switcher)). Python port; in Claude Code use `/switch-org`. **Plugin change:** `org-profiles.json` and `org-snapshots/` live in `~/.idmc_toolkit/org-switcher/` (set `IDMC_ORG_SWITCHER_HOME` to change), not next to the script. Copy the example there instead of into this folder.

Switches Claude Desktop between multiple IDMC orgs by updating the MCP config and restarting Claude. After the first login per org, switching is fully automatic — no browser tabs.

Supports **Windows** and **macOS** *(macOS support is untested — feedback welcome)*.

## Prerequisites

- Python 3.8 or later (standard library only). Claude Desktop's MCP entries use `npx mcp-remote`, so Claude Desktop needs Node.js; this tool does not.
- Claude Desktop installed
- Administrator access to each IDMC org you want to switch between

---

## Setup

### Step 1 — Clone the repo and run the wizard

**Windows:**
```
git clone https://github.com/errcoughsf/idmc-org-switcher.git
cd idmc-org-switcher
mkdir %USERPROFILE%\.idmc_toolkit\org-switcher
copy org-profiles.example.json %USERPROFILE%\.idmc_toolkit\org-switcher\org-profiles.json
python3 switch_org.py --add
```

**macOS:**
```
git clone https://github.com/errcoughsf/idmc-org-switcher.git
cd idmc-org-switcher
mkdir -p ~/.idmc_toolkit/org-switcher && cp org-profiles.example.json ~/.idmc_toolkit/org-switcher/org-profiles.json
python3 switch_org.py --add
```

If `claude_desktop_config.json` doesn't exist yet, the wizard sets it up automatically:

1. It queries the IDMC MCP server registry for your org's available servers (typically 30+)
2. It lists them all and asks you to pick up to 20 — the IDMC OAuth client supports a maximum of 20 redirect URIs
3. It scans for 20 available local ports and prints the exact redirect URIs to register

```
Fetching MCP servers from registry... found 33 servers

  Available MCP servers:

   1.  idmc-access-management-server
   2.  idmc-asset-management-server
   ...
  33.  idmc-workflow-server

Your IDMC OAuth client supports a maximum of 20 redirect URIs.
Select exactly 20 servers by entering their numbers (comma or space separated).

  Enter 20 server numbers (e.g. 1, 3, 5-10, 12): 1-20

Scanning for available ports... found 20 open ports

Register these redirect URIs in your IDMC OAuth client (Public type, Auth Code + PKCE):
http://127.0.0.1:8898/oauth/callback, http://127.0.0.1:8899/oauth/callback, ...
```

### Step 2 — Create an OAuth client in IDMC

Using the redirect URIs printed in Step 1:

1. Log in to your IDMC org
2. Go to **Administrator** → **OAuth2 Clients** (or search "OAuth" in the top nav)
3. Click **New OAuth2 Client**
4. Fill in the fields:
   - **Client type:** **Public** (not Confidential — public clients use PKCE without a client secret, which is what mcp-remote requires)
   - **Grant type:** Authorization Code
   - **PKCE:** Enabled (required)
   - **Redirect URIs:** paste the URIs printed by the wizard
5. Save and copy the **Client ID**

> If you get an `AUTHZ_014 invalid_request` error when logging in later, it means one of the redirect URIs is missing or was entered incorrectly.

### Step 3 — Finish the wizard

Back in the terminal, the wizard will ask for your Client ID and IDMC login credentials. Once complete, your first org is configured.

Run `python3 switch_org.py --add` again for each additional org.

---

## Switching orgs

```
python3 switch_org.py my-org-name
python3 switch_org.py another-org
```

Or use the interactive menu launcher:
- **Windows:** double-click `switch-org.bat`
- **macOS:** run `./switch-org.sh` in a terminal (make it executable first with `chmod +x switch-org.sh`)

---

## Adding another org later

```
python3 switch_org.py --add
```

Or choose `[a]` from the interactive menu.

---

## How it works

1. Detects which org is currently active from `claude_desktop_config.json`
2. Saves that org's OAuth tokens to `org-snapshots/<org-name>/`
3. Updates the config with the new org's client ID and MCP URLs
4. Restores the target org's saved tokens (or clears the cache if first visit)
5. Kills and relaunches Claude Desktop

The first switch to a new org opens a browser login once. All future switches restore saved tokens and mcp-remote silently refreshes them — no browser required.

Saved token snapshots live in `org-snapshots/` (git-ignored — your credentials never leave your machine).
