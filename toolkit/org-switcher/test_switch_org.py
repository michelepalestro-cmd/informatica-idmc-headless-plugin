#!/usr/bin/env python3
"""Tests for switch_org.py (port of the original test.js).

Run: python3 test_switch_org.py      (set ORG_SWITCHER_OFFLINE=1 to skip the [live] registry tests)
Unit tests need no I/O; [fs] tests use temp folders; [live] tests call the public IDMC MCP registry.
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ["IDMC_ORG_SWITCHER_HOME"] = tempfile.mkdtemp(prefix="org-switcher-home-")
import switch_org as so  # noqa: E402

LIVE_DOMAIN = "dmp-us.informaticacloud.com"


def make_config(client_id="OLD_ID"):
    def entry(name):
        return {"command": "cmd", "args": ["/c", "npx", "-y", "mcp-remote", f"https://mcp.{LIVE_DOMAIN}/{name}/mcp",
                                           "8898", "--static-oauth-client-info", so._cid_arg(client_id)]}
    return {"mcpServers": {"idmc-a": entry("a"), "idmc-b": entry("b")}}


class Unit(unittest.TestCase):
    def test_max_servers(self):
        self.assertEqual(so.MAX_SERVERS, 20)

    def test_selection(self):
        self.assertEqual(so.parse_selection("1, 3, 5", 10)[0], [1, 3, 5])
        self.assertEqual(so.parse_selection("1-5", 10)[0], [1, 2, 3, 4, 5])
        self.assertEqual(so.parse_selection("1-3, 7, 9-10", 15)[0], [1, 2, 3, 7, 9, 10])
        self.assertEqual(so.parse_selection("1-5 3 4", 10)[0], [1, 2, 3, 4, 5])
        self.assertEqual(so.parse_selection("10 11 12", 20)[0], [10, 11, 12])
        self.assertEqual(so.parse_selection("0, 5, 100", 10)[1], [0, 100])

    def test_open_ports(self):
        ports = so.find_open_ports(5, 19810)
        self.assertEqual(len(ports), 5)
        self.assertEqual(len(set(ports)), 5)
        self.assertTrue(all(1 <= p <= 65535 for p in ports))

    def test_build_mcp_servers(self):
        servers = [{"name": "idmc-a", "url": "https://mcp.x/a"}]
        win = so.build_mcp_servers(servers, [9001], "CID", windows=True)["idmc-a"]
        mac = so.build_mcp_servers(servers, [9001], "CID", windows=False)["idmc-a"]
        self.assertEqual(win["command"], "cmd")
        self.assertEqual(win["args"][:3], ["/c", "npx", "-y"])
        self.assertEqual(mac["command"], "npx")
        self.assertIn("9001", mac["args"])
        self.assertEqual(json.loads(mac["args"][-1])["client_id"], "CID")


class Fs(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="org-switcher-test-")
        self.cfg = os.path.join(self.dir, "claude_desktop_config.json")
        self._saved = (so.TOKEN_CACHE_DIR, so.SNAPSHOTS_DIR)
        so.TOKEN_CACHE_DIR = os.path.join(self.dir, "mcp-cache")
        so.SNAPSHOTS_DIR = os.path.join(self.dir, "snapshots")

    def tearDown(self):
        so.TOKEN_CACHE_DIR, so.SNAPSHOTS_DIR = self._saved
        shutil.rmtree(self.dir, ignore_errors=True)

    def write_cfg(self, cid="OLD_ID"):
        so._write_json(self.cfg, make_config(cid))

    def test_apply_updates_client_id_and_backs_up(self):
        self.write_cfg()
        so.apply_profile(self.cfg, {"mcp_client_id": "NEW_ID"})
        for s in so._read_json(self.cfg)["mcpServers"].values():
            i = s["args"].index("--static-oauth-client-info")
            self.assertEqual(json.loads(s["args"][i + 1])["client_id"], "NEW_ID")
        self.assertEqual(len([f for f in os.listdir(self.dir) if ".bak." in f]), 1)

    def test_apply_sets_claire_agent(self):
        self.write_cfg()
        agent = {"username": "user@example.com", "password": "secret"}
        so.apply_profile(self.cfg, {"mcp_client_id": "X", "claire_agent": agent})
        self.assertEqual(so._read_json(self.cfg)["claireIDMCAgent"], agent)

    def test_apply_swaps_host_and_callback_path(self):
        self.write_cfg()
        so.apply_profile(self.cfg, {"mcp_client_id": "X", "mcp_base_url": "https://mcp.dmp-eu.example.com",
                                    "mcp_callback_path": "/cb"})
        args = so._read_json(self.cfg)["mcpServers"]["idmc-a"]["args"]
        self.assertIn("https://mcp.dmp-eu.example.com/a/mcp", args)
        self.assertEqual(args[args.index("--callback-path") + 1], "/cb")
        so.apply_profile(self.cfg, {"mcp_client_id": "X"})
        self.assertNotIn("--callback-path", so._read_json(self.cfg)["mcpServers"]["idmc-a"]["args"])

    def test_detect_current_org(self):
        self.write_cfg("CLIENT_123")
        profs = {"my-org": {"mcp_client_id": "CLIENT_123"}, "other-org": {"mcp_client_id": "CLIENT_999"}}
        self.assertEqual(so.detect_current_org(profs, self.cfg), "my-org")
        self.assertIsNone(so.detect_current_org({"org-a": {"mcp_client_id": "OTHER"}}, self.cfg))
        self.assertIsNone(so.detect_current_org(profs, os.path.join(self.dir, "missing.json")))

    def test_detect_reads_config_written_by_node_version(self):
        cfg = make_config()
        for s in cfg["mcpServers"].values():
            s["args"][-1] = '{"client_id":"NODE_ID"}'  # JSON.stringify form
        so._write_json(self.cfg, cfg)
        self.assertEqual(so.detect_current_org({"o": {"mcp_client_id": "NODE_ID"}}, self.cfg), "o")

    def test_token_snapshot_round_trip(self):
        os.makedirs(so.TOKEN_CACHE_DIR)
        for name in ("abc123_tokens.json", "abc123_discovery_state_uuid.json", "abc123_code_verifier.txt"):
            with open(os.path.join(so.TOKEN_CACHE_DIR, name), "w") as f:
                f.write("{}")
        so.save_token_snapshot("test-org")
        so.clear_token_cache()
        self.assertEqual(os.listdir(so.TOKEN_CACHE_DIR), [])
        self.assertTrue(so.restore_token_snapshot("test-org"))
        self.assertEqual(sorted(os.listdir(so.TOKEN_CACHE_DIR)),
                         ["abc123_discovery_state_uuid.json", "abc123_tokens.json"])  # .txt not kept

    def test_restore_false_without_snapshot(self):
        self.assertFalse(so.restore_token_snapshot("missing-org"))


@unittest.skipIf(os.environ.get("ORG_SWITCHER_OFFLINE"), "offline")
class Live(unittest.TestCase):
    def test_registry(self):
        servers = so.fetch_mcp_servers(LIVE_DOMAIN)
        self.assertTrue(servers)
        for s in servers:
            self.assertTrue(s["name"].startswith("idmc-"), s["name"])
            self.assertTrue(s["url"].startswith("https://"), s["url"])
        print(f"\n    registry returned {len(servers)} servers")

    def test_bad_domain_fails(self):
        with self.assertRaises(Exception):
            so.fetch_mcp_servers("invalid.example.invalid", timeout=10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
