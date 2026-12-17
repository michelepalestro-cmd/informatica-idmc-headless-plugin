#!/usr/bin/env python3
"""Switch Claude Desktop between IDMC orgs.

Rewrites claude_desktop_config.json, swaps OAuth token snapshots and restarts the app.
Usage: python3 switch_org.py [org-name | --add]
Supports Windows and macOS. Standard library only.

Python port of the IDMC Org Switcher by Errick Coughlin (see NOTICE).
"""
import datetime
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
import urllib.parse
import urllib.request

IS_MAC = sys.platform == "darwin"
IS_WIN = os.name == "nt"
HOME = os.path.expanduser("~")

# Claude Desktop config location differs by OS.
MAIN_CONFIG = (
    os.path.join(HOME, "Library", "Application Support", "Claude", "claude_desktop_config.json")
    if IS_MAC
    else os.path.join(os.environ.get("LOCALAPPDATA", ""), "Claude", "claude_desktop_config.json")
)

# mcp-remote stores OAuth tokens here on both platforms.
TOKEN_CACHE_DIR = os.path.join(HOME, ".mcp-auth", "mcp-remote-v1")

# Kept OUTSIDE the plugin folder (plugin updates replace that folder, and these hold secrets).
STATE_DIR = os.environ.get("IDMC_ORG_SWITCHER_HOME") or os.path.join(HOME, ".idmc_toolkit", "org-switcher")
SNAPSHOTS_DIR = os.path.join(STATE_DIR, "org-snapshots")
PROFILES_PATH = os.path.join(STATE_DIR, "org-profiles.json")

# IDMC OAuth clients allow at most 20 redirect URIs; one port (URI) per MCP server.
MAX_SERVERS = 20


def _read_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def _write_json(p, data):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(data, indent=2) + "\n")


def _cid_arg(client_id):
    # Same compact form JSON.stringify produces, so detection matches either tool's output.
    return json.dumps({"client_id": client_id}, separators=(",", ":"))


# --- registry ---

def fetch_mcp_servers(domain, timeout=30):
    """All MCP servers from the (unauthenticated, cursor-paged) IDMC registry.
    'com.informatica.idmc/data-server' becomes 'idmc-data-server'."""
    servers, cursor = [], None
    while True:
        url = f"https://hdm.{domain}/mcp-registry/v0.1/servers?limit=100"
        if cursor:
            url += "&cursor=" + urllib.parse.quote(cursor, safe="")
        with urllib.request.urlopen(url, timeout=timeout) as r:
            data = json.loads(r.read().decode("utf-8"))
        servers += data.get("servers") or []
        cursor = data.get("nextCursor")
        if not cursor:
            break
    out = []
    for s in servers:
        srv = s.get("server") or {}
        remotes = srv.get("remotes") or []
        u = remotes[0].get("url") if remotes else None
        if u:  # drop entries with no remote URL
            out.append({"name": srv["name"].replace("com.informatica.idmc/", "idmc-", 1).replace("/", "-"), "url": u})
    return out


# --- helpers ---

def find_data_config():
    """Windows: some installs keep a second config in Claude-Data/<version>/; both must be updated."""
    if IS_MAC:
        return None
    root = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Claude-Data")
    if not os.path.isdir(root):
        return None
    for sub in os.listdir(root):
        p = os.path.join(root, sub, "claude_desktop_config.json")
        if os.path.exists(p):
            return p
    return None


def detect_current_org(profiles, cfg_path=None):
    """Active org = profile whose mcp_client_id matches the first MCP server's client_id."""
    cfg_path = cfg_path or MAIN_CONFIG
    if not os.path.exists(cfg_path):
        return None
    try:
        servers = list((_read_json(cfg_path).get("mcpServers") or {}).values())
        if not servers:
            return None
        args = servers[0]["args"]
        client_id = json.loads(args[args.index("--static-oauth-client-info") + 1])["client_id"]
    except (ValueError, KeyError, IndexError, TypeError, OSError):
        return None
    return next((k for k, v in profiles.items() if v.get("mcp_client_id") == client_id), None)


def get_claude_aumid():
    """Windows: Claude Desktop's AppX family name, to launch it via shell:AppsFolder."""
    if not IS_WIN:
        return None
    try:
        name = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "Get-AppxPackage -Name Claude | Select-Object -First 1 -ExpandProperty PackageFamilyName"],
            capture_output=True, text=True, timeout=30).stdout.strip()
        return name + "!App" if name else None
    except (OSError, subprocess.SubprocessError):
        return None


def backup_config(cfg_path):
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M%S")
    shutil.copyfile(cfg_path, f"{cfg_path}.bak.{stamp}")


def apply_profile(cfg_path, profile):
    """Rewrite a Desktop config for the target org: client_id, MCP host, optional --callback-path,
    and the claireIDMCAgent block."""
    config = _read_json(cfg_path)
    for server in (config.get("mcpServers") or {}).values():
        args = server["args"]
        if "--static-oauth-client-info" in args:
            i = args.index("--static-oauth-client-info")
            if i + 1 < len(args):
                args[i + 1] = _cid_arg(profile["mcp_client_id"])
        if profile.get("mcp_base_url"):
            host = urllib.parse.urlsplit(profile["mcp_base_url"]).netloc
            for n, a in enumerate(args):
                if isinstance(a, str) and a.startswith("https://mcp."):
                    args[n] = urllib.parse.urlsplit(a)._replace(netloc=host).geturl()
        cp = args.index("--callback-path") if "--callback-path" in args else -1
        if profile.get("mcp_callback_path"):
            if cp >= 0:
                args[cp + 1] = profile["mcp_callback_path"]
            else:
                args += ["--callback-path", profile["mcp_callback_path"]]
        elif cp >= 0:
            del args[cp:cp + 2]
    if profile.get("claire_agent"):
        config["claireIDMCAgent"] = dict(profile["claire_agent"])
    backup_config(cfg_path)
    _write_json(cfg_path, config)
    print("  Updated:", cfg_path)


# --- token snapshots ---

def save_token_snapshot(org_name):
    """Copy mcp-remote's .json token files to org-snapshots/<org>/ (the .txt verifiers are ephemeral)."""
    if not os.path.isdir(TOKEN_CACHE_DIR):
        return
    snap = os.path.join(SNAPSHOTS_DIR, org_name)
    os.makedirs(snap, exist_ok=True)
    files = [f for f in os.listdir(TOKEN_CACHE_DIR) if f.endswith(".json")]
    for f in files:
        shutil.copyfile(os.path.join(TOKEN_CACHE_DIR, f), os.path.join(snap, f))
    print(f"  Saved {len(files)} token files for {org_name}")


def _clear_dir(d):
    files = os.listdir(d)
    for f in files:
        os.remove(os.path.join(d, f))
    return files


def restore_token_snapshot(org_name):
    """Replace the token cache with a saved snapshot; False if the org has none yet.
    mcp-remote refreshes expired access tokens itself, so a stale snapshot still works."""
    snap = os.path.join(SNAPSHOTS_DIR, org_name)
    if not os.path.isdir(snap) or not os.listdir(snap):
        return False
    # Orgs share URL-based cache keys, so leftovers would collide: clear first.
    if os.path.isdir(TOKEN_CACHE_DIR):
        _clear_dir(TOKEN_CACHE_DIR)
    else:
        os.makedirs(TOKEN_CACHE_DIR, exist_ok=True)
    files = os.listdir(snap)
    for f in files:
        shutil.copyfile(os.path.join(snap, f), os.path.join(TOKEN_CACHE_DIR, f))
    print(f"  Restored {len(files)} token files for {org_name}")
    return True


def clear_token_cache():
    """Empty the cache so mcp-remote opens a browser for a fresh login."""
    if os.path.isdir(TOKEN_CACHE_DIR):
        print(f"  Cleared {len(_clear_dir(TOKEN_CACHE_DIR))} cached OAuth tokens")


# --- process management ---

def kill_claude():
    """Stop Claude Desktop and its mcp-remote children, never the Claude Code CLI.
    Windows: only claude.exe under the AppX install path. Mac: only the process named 'Claude'."""
    try:
        if IS_MAC:
            out = subprocess.run(["pgrep", "-x", "Claude"], capture_output=True, text=True).stdout
            pids = out.split()
            if pids:
                subprocess.run(["kill", *pids], capture_output=True)
                time.sleep(0.6)
                for pid in pids:
                    subprocess.run(["pkill", "-P", pid], capture_output=True)
                time.sleep(0.3)
        else:
            ps = (
                "$loc = (Get-AppxPackage -Name Claude -ErrorAction SilentlyContinue | Select-Object -First 1).InstallLocation;"
                "if ($loc) {"
                "$desktopPids = (Get-Process claude -ErrorAction SilentlyContinue | "
                "Where-Object { $_.Path -like ($loc + '\\*') }).Id;"
                "$desktopPids | ForEach-Object { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue };"
                "Start-Sleep -Milliseconds 600;"
                "if ($desktopPids) {"
                "Get-CimInstance Win32_Process | "
                "Where-Object { $_.CommandLine -like '*mcp-remote*' -and $desktopPids -contains $_.ParentProcessId } | "
                "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
                "};"
                "Start-Sleep -Milliseconds 300"
                "}"
            )
            subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                           capture_output=True, check=True)
        print("  Stopped Claude Desktop")
        return True
    except (OSError, subprocess.SubprocessError):
        return False


def launch_claude(aumid):
    """Relaunch after 1.5 s (lets the OS release file handles). PowerShell Start-Process avoids the
    stray File Explorer window that explorer.exe opens for shell: URIs."""
    if not IS_MAC and not aumid:
        print("  Could not detect Claude package - please launch Claude Desktop manually.")
        return
    time.sleep(1.5)
    cmd = (["open", "-a", "Claude"] if IS_MAC else
           ["powershell.exe", "-NoProfile", "-Command", f'Start-Process "shell:AppsFolder\\{aumid}"'])
    try:
        kw = {"start_new_session": True} if IS_MAC else {
            "creationflags": subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP}
        subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kw)
        print("  Launched Claude Desktop")
    except OSError:
        print("  Auto-launch failed - please launch Claude Desktop manually.")


# --- core switch ---

def switch_org(org_name, profiles):
    profile = profiles.get(org_name)
    if not profile:
        sys.exit(f'\nOrg "{org_name}" not found. Available: {", ".join(profiles)}')
    print(f"\nSwitching to: {org_name}  ({profile.get('description', '')})\n")

    # Capture the current org BEFORE the config changes.
    current = detect_current_org(profiles)
    if current and current != org_name:
        save_token_snapshot(current)

    for cfg in [p for p in (MAIN_CONFIG, find_data_config()) if p]:
        apply_profile(cfg, profile)

    has_snapshot = restore_token_snapshot(org_name)
    if not has_snapshot:
        clear_token_cache()
        print("  No saved tokens for this org - you will need to log in once.")

    aumid = get_claude_aumid()  # before the kill, while the package query still works
    kill_claude()
    launch_claude(aumid)
    msg = ("Claude Desktop is restarting with saved tokens - no login required." if has_snapshot else
           "Claude Desktop is restarting - log in to the MCPs once and future switches will be automatic.")
    print(f"\nDone. {msg}\n")


# --- port scanner ---

def is_port_available(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(("127.0.0.1", port))
            return True
        except OSError:
            return False


def find_open_ports(count, start_port=8898):
    """One OAuth callback listener port per MCP server, scanned rather than hardcoded."""
    ports, port = [], start_port
    while len(ports) < count:
        if port > 65535:
            raise RuntimeError("Could not find enough open ports")
        if is_port_available(port):
            ports.append(port)
        port += 1
    return ports


# --- setup wizard ---

def ask(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        return ""


def parse_selection(text, total):
    """'1, 3, 5-10' -> (sorted unique 1-based indices, out-of-range numbers)."""
    idx = set()
    for part in re.split(r"[\s,]+", text):
        m = re.fullmatch(r"(\d+)-(\d+)", part)
        if m:
            idx.update(range(int(m.group(1)), int(m.group(2)) + 1))
        elif part.isdigit():
            idx.add(int(part))
    return sorted(idx), sorted(n for n in idx if n < 1 or n > total)


def select_servers(servers):
    print("\n  Available MCP servers:\n")
    for i, s in enumerate(servers, 1):
        print(f"    {i:>2}.  {s['name']}")
    print("")
    if len(servers) <= MAX_SERVERS:
        print(f"  All {len(servers)} servers will be configured (within the 20-server OAuth limit).\n")
        return servers
    print(f"  Your IDMC OAuth client supports a maximum of {MAX_SERVERS} redirect URIs.")
    print(f"  Select exactly {MAX_SERVERS} servers by entering their numbers (comma or space separated).\n")
    while True:
        text = ask(f"  Enter {MAX_SERVERS} server numbers (e.g. 1, 3, 5-10, 12): ")
        if not text:
            sys.exit("\n  Cancelled.\n")
        idx, invalid = parse_selection(text, len(servers))
        if invalid:
            print(f"  Invalid numbers: {', '.join(map(str, invalid))} - must be between 1 and {len(servers)}. Try again.\n")
            continue
        if len(idx) != MAX_SERVERS:
            print(f"  Selected {len(idx)} server(s) - you must select exactly {MAX_SERVERS}. Try again.\n")
            continue
        chosen = [servers[n - 1] for n in idx]
        print("\n  Selected servers:")
        for s in chosen:
            print(f"    - {s['name']}")
        print("")
        return chosen


def build_mcp_servers(servers, ports, client_id, windows=IS_WIN):
    """One mcp-remote entry per server, each on its own port (Windows wraps npx in cmd /c)."""
    out = {}
    for s, port in zip(servers, ports):
        args = ["-y", "mcp-remote", s["url"], str(port), "--static-oauth-client-info", _cid_arg(client_id)]
        out[s["name"]] = {"command": "cmd", "args": ["/c", "npx", *args]} if windows else {"command": "npx", "args": args}
    return out


def setup_config():
    """First run: registry -> pick servers -> scan ports -> print redirect URIs -> client id -> write config."""
    print("\n  Setting up Claude Desktop MCP config...\n")
    domain = ask("  IDMC host (e.g. dmp-us.informaticacloud.com):  ")
    if not domain:
        sys.exit("\n  Cancelled.\n")
    print("\n  Fetching MCP servers from registry...", end="", flush=True)
    try:
        all_servers = fetch_mcp_servers(domain)
        print(f" found {len(all_servers)} servers\n")
    except Exception:
        sys.exit(" failed - registry unreachable. Check your IDMC host.\n")
    servers = select_servers(all_servers)
    print("  Scanning for available ports...", end="", flush=True)
    ports = find_open_ports(len(servers))
    print(f" found {len(ports)} open ports\n")
    print("  Register these redirect URIs in your IDMC OAuth client (Public type, Auth Code + PKCE):\n")
    print("  " + ", ".join(f"http://127.0.0.1:{p}/oauth/callback" for p in ports) + "\n")
    client_id = ask("  OAuth Client ID (create the client in IDMC first, then paste here): ")
    if not client_id:
        sys.exit("\n  Cancelled.\n")
    if os.path.exists(MAIN_CONFIG):
        backup_config(MAIN_CONFIG)
    os.makedirs(os.path.dirname(MAIN_CONFIG), exist_ok=True)
    _write_json(MAIN_CONFIG, {"mcpServers": build_mcp_servers(servers, ports, client_id)})
    print("\n  Wrote:", MAIN_CONFIG)


def load_profiles():
    if not os.path.exists(PROFILES_PATH):
        return {"profiles": {}}
    return _read_json(PROFILES_PATH)


def save_profiles(data):
    os.makedirs(STATE_DIR, exist_ok=True)
    _write_json(PROFILES_PATH, data)
    if not IS_WIN:
        os.chmod(PROFILES_PATH, 0o600)  # holds a password


def add_new_org():
    import getpass
    if not os.path.exists(MAIN_CONFIG):
        setup_config()
    existing = load_profiles()
    print("\n  Add an org profile\n")
    key = ask("  Profile name (e.g. my-org):                    ")
    description = ask("  Description (e.g. My Org - US):                ")
    domain = ask("  IDMC host (e.g. dmp-us.informaticacloud.com):  ")
    client_id = ask("  OAuth Client ID:                                ")
    username = ask("  IDMC username:                                  ")
    pw = getpass.getpass("  IDMC password (hidden):                         ")
    if not (key and domain and client_id and username):
        sys.exit("\n  Cancelled - profile name, host, client ID, and username are required.\n")
    existing.setdefault("profiles", {})[key] = {
        "description": description or key,
        "mcp_client_id": client_id,
        "mcp_base_url": f"https://mcp.{domain}",
        "claire_agent": {
            "username": username,
            "password": pw,
            "identity_url": f"https://{domain}/identity-service",
            "client_id": "cdlg_app",  # fixed id for the CLAIRE agent tool, not the MCP OAuth client
            "claire_api_url": f"https://claire-gpt-api.{domain}",
        },
    }
    save_profiles(existing)
    print(f'\n  Org "{key}" added.')
    print(f"  Run: python3 switch_org.py {key}\n")


def list_orgs(profiles):
    """Non-interactive listing (no secrets) for /switch-org --list."""
    current = detect_current_org(profiles)
    if not profiles:
        print("No org profiles yet. Run: python3 switch_org.py --add")
    for n, p in profiles.items():
        print(f"  {'*' if n == current else ' '} {n:<20} {p.get('description', '')}")


def main(argv):
    profiles = load_profiles().get("profiles", {})
    arg = argv[1] if len(argv) > 1 else None
    if arg == "--add":
        return add_new_org()
    if arg == "--list":
        return list_orgs(profiles)
    if arg:
        return switch_org(arg, profiles)
    names = list(profiles)
    print("\nAvailable IDMC orgs:\n")
    for i, n in enumerate(names, 1):
        print(f"  [{i}] {n:<20} {profiles[n].get('description', '')}")
    print("\n  [a] Add a new org\n")
    answer = ask("Select org (number, name, or a): ")
    if answer.lower() == "a":
        return add_new_org()
    chosen = names[int(answer) - 1] if answer.isdigit() and 1 <= int(answer) <= len(names) else answer
    switch_org(chosen, profiles)


if __name__ == "__main__":
    main(sys.argv)
