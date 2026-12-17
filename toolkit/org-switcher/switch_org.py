#!/usr/bin/env python3
"""Switch Claude Desktop between IDMC orgs. Standard-library Python, no Node.js.

  python3 switch_org.py                 interactive menu
  python3 switch_org.py <org>           switch Claude Desktop to that org (restarts Claude Desktop)
  python3 switch_org.py --add           wizard: pick MCP servers, get the ONE redirect URI, save the org
  python3 switch_org.py --list          orgs, '*' = active (no secrets)
  python3 switch_org.py --login [org]   browser sign-in to every server of an org now (default: the active org)

Claude Desktop runs the plugin's own Python bridge (toolkit/lib/idmc_mcp_bridge.py) as one MCP server, "idmc", that
serves all of the org's managed MCP servers. The bridge signs in with a Public OAuth client (Authorization Code + PKCE)
on one local callback port, so the OAuth client needs one redirect URI, and there is no 20-server limit. Every org
keeps its own client file and token cache under ~/.idmc_toolkit/org-switcher/orgs/<org>/, so switching back to an org
needs no new login. The bridge is read-only unless the profile sets "allow_writes": true.

Python port and redesign of the IDMC Org Switcher by Errick Coughlin (see NOTICE).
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
HERE = os.path.dirname(os.path.abspath(__file__))
BRIDGE = os.path.join(os.path.dirname(HERE), "lib", "idmc_mcp_bridge.py")
ENTRY = "idmc"  # the one Claude Desktop MCP entry this tool owns

MAIN_CONFIG = (
    os.path.join(HOME, "Library", "Application Support", "Claude", "claude_desktop_config.json")
    if IS_MAC
    else os.path.join(os.environ.get("LOCALAPPDATA", ""), "Claude", "claude_desktop_config.json")
)

# Kept OUTSIDE the plugin folder (plugin updates replace that folder, and these hold secrets).
STATE_DIR = os.environ.get("IDMC_ORG_SWITCHER_HOME") or os.path.join(HOME, ".idmc_toolkit", "org-switcher")
PROFILES_PATH = os.path.join(STATE_DIR, "org-profiles.json")
ORGS_DIR = os.path.join(STATE_DIR, "orgs")


def _read_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def _write_json(p, data, private=False):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600 if private else 0o644)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(data, indent=2) + "\n")


# --- registry ---

def fetch_mcp_servers(domain, timeout=30):
    """All MCP servers from the (unauthenticated, cursor-paged) IDMC registry:
    [{name: 'idmc-<x>', context: '<x>', url: 'https://mcp.<domain>/mcp-servers/public/<x>'}]."""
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
            out.append({"name": srv["name"].replace("com.informatica.idmc/", "idmc-", 1).replace("/", "-"),
                        "context": urllib.parse.urlsplit(u).path.rstrip("/").split("/")[-1], "url": u})
    return out


def split_contexts(servers):
    """(MCP_BASE, [contexts]) from registry entries; every URL must share one base."""
    bases = {s["url"][: len(s["url"]) - len(s["context"])] for s in servers}
    if len(bases) != 1:
        raise ValueError("the selected servers do not share one base URL: %s" % sorted(bases))
    return bases.pop(), [s["context"] for s in servers]


# --- per-org files ---

def org_dir(org):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", org or ""):
        raise ValueError("org name may hold letters, digits, '.', '_' and '-' only")
    return os.path.join(ORGS_DIR, org)


def env_path(org):
    return os.path.join(org_dir(org), "mcp_client.env")


def write_org_env(org, profile):
    """The bridge's client file for this org (no secret: public client)."""
    lines = ["# written by switch_org.py from org-profiles.json; edit the profile, not this file",
             "IDMC_AUTH=pkce",
             f"IDMC_CLIENT_ID={profile['mcp_client_id']}",
             f"MCP_BASE={profile['mcp_base_url'].rstrip('/')}/",
             f"MCP_CONTEXTS={','.join(profile['mcp_contexts'])}",
             f"IDMC_CALLBACK_PORT={profile['callback_port']}"]
    if profile.get("mcp_callback_path"):
        lines.append(f"IDMC_CALLBACK_PATH={profile['mcp_callback_path']}")
    if profile.get("allow_writes"):
        lines.append("IDMC_MCP_ALLOW_WRITES=1")
    p = env_path(org)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return p


def has_tokens(org):
    return os.path.exists(env_path(org) + ".tokens.json")


# --- Claude Desktop config ---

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


def _is_old_mcp_remote(entry):
    """An entry written by the Node.js version (npx mcp-remote <https://mcp....>)."""
    args = entry.get("args") or []
    return "mcp-remote" in args and any(isinstance(a, str) and a.startswith("https://mcp.") for a in args)


def detect_current_org(profiles, cfg_path=None):
    """Active org = the org folder named in the 'idmc' entry's --env argument."""
    cfg_path = cfg_path or MAIN_CONFIG
    try:
        args = _read_json(cfg_path)["mcpServers"][ENTRY]["args"]
        org = os.path.basename(os.path.dirname(args[args.index("--env") + 1]))
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        return None
    return org if org in profiles else None


def backup_config(cfg_path):
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M%S")
    shutil.copyfile(cfg_path, f"{cfg_path}.bak.{stamp}")


def apply_profile(cfg_path, org, profile, python=None):
    """Point the 'idmc' entry at this org's client file; keep every other MCP entry; drop old mcp-remote entries;
    write the claireIDMCAgent block. Backs the file up first."""
    config = _read_json(cfg_path) if os.path.exists(cfg_path) else {}
    servers = config.setdefault("mcpServers", {})
    removed = [k for k, v in servers.items() if k != ENTRY and isinstance(v, dict) and _is_old_mcp_remote(v)]
    for k in removed:
        del servers[k]
    servers[ENTRY] = {"command": python or sys.executable, "args": [BRIDGE, "--env", env_path(org)]}
    if profile.get("claire_agent"):
        config["claireIDMCAgent"] = dict(profile["claire_agent"])
    else:
        config.pop("claireIDMCAgent", None)
    if os.path.exists(cfg_path):
        backup_config(cfg_path)
    _write_json(cfg_path, config, private=bool(profile.get("claire_agent")))
    print("  Updated:", cfg_path + (f" (replaced {len(removed)} npx mcp-remote entries)" if removed else ""))
    return removed


# --- sign-in ---

def login(org):
    """Browser sign-in to each of the org's servers through the bridge; tokens land in the org's folder."""
    print(f"\n  Signing in to {org}: a browser tab opens per server (after the first, IDMC usually remembers you).\n")
    r = subprocess.run([sys.executable, BRIDGE, "--env", env_path(org), "--login"])
    return r.returncode == 0


# --- process management ---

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


def kill_claude():
    """Stop Claude Desktop and the bridge it started, never the Claude Code CLI.
    Windows: only claude.exe under the AppX install path. Mac: only the process named 'Claude'."""
    try:
        if IS_MAC:
            pids = subprocess.run(["pgrep", "-x", "Claude"], capture_output=True, text=True).stdout.split()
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
                "Where-Object { $_.CommandLine -like '*idmc_mcp_bridge*' -and $desktopPids -contains $_.ParentProcessId } | "
                "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
                "};"
                "Start-Sleep -Milliseconds 300"
                "}"
            )
            subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], capture_output=True, check=True)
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

def switch_org(org, profiles, restart=True):
    profile = profiles.get(org)
    if not profile:
        sys.exit(f'\nOrg "{org}" not found. Available: {", ".join(profiles) or "(none - run --add)"}')
    print(f"\nSwitching to: {org}  ({profile.get('description', '')})\n")
    write_org_env(org, profile)
    for cfg in [p for p in (MAIN_CONFIG, find_data_config()) if p]:
        apply_profile(cfg, org, profile)
    signed_in = has_tokens(org)
    if not signed_in:
        print("  No saved sign-in for this org yet.")
        signed_in = login(org)
    if not restart:
        return
    aumid = get_claude_aumid()  # before the kill, while the package query still works
    kill_claude()
    launch_claude(aumid)
    msg = ("Claude Desktop is restarting with this org's saved sign-in." if signed_in else
           "Claude Desktop is restarting; it will open the browser to sign in.")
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
    print("\n  Only pick servers your OAuth client will be granted. Each one asks for a sign-in the first time.\n")
    while True:
        text = ask("  Server numbers (e.g. 1, 3, 5-10) or Enter for all: ")
        if not text:
            return servers
        idx, invalid = parse_selection(text, len(servers))
        if invalid:
            print(f"  Invalid numbers: {', '.join(map(str, invalid))} - must be between 1 and {len(servers)}. Try again.\n")
            continue
        if not idx:
            continue
        chosen = [servers[n - 1] for n in idx]
        print("\n  Selected servers:")
        for s in chosen:
            print(f"    - {s['name']}")
        return chosen


def load_profiles():
    if not os.path.exists(PROFILES_PATH):
        return {"profiles": {}}
    return _read_json(PROFILES_PATH)


def save_profiles(data):
    _write_json(PROFILES_PATH, data, private=True)  # may hold the CLAIRE agent password


def add_new_org():
    import getpass
    existing = load_profiles()
    print("\n  Add an IDMC org\n")
    domain = ask("  IDMC host (e.g. dmp-us.informaticacloud.com):  ")
    if not domain:
        sys.exit("\n  Cancelled.\n")
    print("\n  Fetching MCP servers from registry...", end="", flush=True)
    try:
        all_servers = fetch_mcp_servers(domain)
        print(f" found {len(all_servers)} servers")
    except Exception:
        sys.exit(" failed - registry unreachable. Check your IDMC host.\n")
    servers = select_servers(all_servers)
    base, contexts = split_contexts(servers)
    used = {p.get("callback_port") for p in existing.get("profiles", {}).values()}
    port = next(p for p in find_open_ports(len(used) + 1) if p not in used)
    print("\n  In IDMC: Administrator > OAuth2 Clients > New: type Public, grant Authorization Code, PKCE on,")
    print("  give it the servers above, and register this ONE redirect URI:\n")
    print(f"    http://127.0.0.1:{port}/oauth/callback\n")
    client_id = ask("  OAuth Client ID (create the client first, then paste here): ")
    key = ask("  Profile name (e.g. my-org):                    ")
    description = ask("  Description (e.g. My Org - US):                ")
    writes = ask("  Offer tools that CHANGE the org? [y/N]:        ").lower() == "y"
    print("\n  Optional: the CLAIRE agent tool logs in with a user name and password (Enter to skip).")
    username = ask("  IDMC username:                                  ")
    pw = getpass.getpass("  IDMC password (hidden):                         ") if username else ""
    if not (key and client_id):
        sys.exit("\n  Cancelled - profile name and client ID are required.\n")
    org_dir(key)  # validates the name
    prof = {"description": description or key, "mcp_client_id": client_id, "mcp_base_url": base,
            "mcp_contexts": contexts, "callback_port": port, "allow_writes": writes}
    if username:
        prof["claire_agent"] = {
            "username": username,
            "password": pw,
            "identity_url": f"https://{domain}/identity-service",
            "client_id": "cdlg_app",  # fixed id for the CLAIRE agent tool, not the MCP OAuth client
            "claire_api_url": f"https://claire-gpt-api.{domain}",
        }
    existing.setdefault("profiles", {})[key] = prof
    save_profiles(existing)
    print(f'\n  Org "{key}" added. Switch to it with: python3 switch_org.py {key}\n')


def list_orgs(profiles):
    """Non-interactive listing (no secrets)."""
    current = detect_current_org(profiles)
    if not profiles:
        print("No org profiles yet. Run: python3 switch_org.py --add")
    for n, p in profiles.items():
        flag = "*" if n == current else " "
        signed = "signed in" if has_tokens(n) else "not signed in"
        print(f"  {flag} {n:<20} {p.get('description', ''):<30} {len(p.get('mcp_contexts', []))} servers, {signed}")


def main(argv):
    profiles = load_profiles().get("profiles", {})
    arg = argv[1] if len(argv) > 1 else None
    if arg == "--add":
        return add_new_org()
    if arg == "--list":
        return list_orgs(profiles)
    if arg == "--login":
        org = argv[2] if len(argv) > 2 else detect_current_org(profiles)
        if org not in profiles:
            sys.exit("Name an org: python3 switch_org.py --login <org>")
        write_org_env(org, profiles[org])
        return None if login(org) else sys.exit(1)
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
