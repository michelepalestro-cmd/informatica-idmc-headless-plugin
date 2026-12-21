#!/usr/bin/env python3
"""verify_mcp_claims.py: re-check, live and read-only, every MCP claim of BUILD.md before you show the demo.

Never calls run_*, create_* or edit_* tools. Writes verify/mcp_claims.json. Lessons: L-METHOD-173, L-MCP-153, L-MCP-164.

    python verify_mcp_claims.py
"""
from __future__ import annotations
import json, sys, types, urllib.parse as U
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "lib"))
import idmc_mcp as X  # noqa: E402
from idmc_session import Session  # noqa: E402

CFG = json.loads((HERE.parent / "config.json").read_text(encoding="utf-8"))
S = Session(); C = {}; OUT = {}
BAD = ("Unknown tool", "backend request failed", '"isError": true', '"code": -32602')


def cl(srv):
    if srv not in C:
        m, _ = X.make_client(S, types.SimpleNamespace(server=srv, auth="session", env=None)); C[srv] = m.init()
    return C[srv]


def t(step, srv, tool, args, expect="PASS"):
    try:
        r, j = cl(srv).call(tool, args, False); txt = json.dumps(j, default=str)
        st = "FAIL" if (not r.ok or any(b in txt for b in BAD)) else "PASS"
    except Exception as e:  # noqa: BLE001
        j, txt, st = None, str(e), "FAIL"
    ok = st == expect
    OUT[step] = {"server": srv, "tool": tool, "status": st, "expected": expect, "ok": ok, "sample": txt[:300]}
    print(f"{'OK ' if ok else '!! '} {step:<34} {srv}.{tool} -> {st} (expected {expect})")
    return j


t("4 agent health", "troubleshooting", "ts_get_agent_health_summary", {})
t("5 runtime environments", "connectionmanagement", "list_connection_runtime_environments", {})
c = t("6 Salesforce connection", "connectionmanagement", "get_connection_by_name", {"name": CFG["salesforceConnection"]}) or {}
cid = c.get("id") if isinstance(c, dict) else None
if cid:
    t("7 test the connection", "connectionmanagement", "test_connection_by_id", {"id": cid})
    t("9/12 Contact fields", "connectionmanagement", "get_object_metadata", {"id": cid, "objectName": "Contact"})
t("17 DQ assets", "dataqualityassets", "search_assets", {"type": "CLEANSE", "limit": 10})
t("19 mapping design", "troubleshooting", "ts_get_mapping_details_by_name", {"name": "m_sfg_3_contact_dq"})
sc = t("30 schedule", "troubleshooting", "ts_get_schedule_details", {}) or {}
for x in sc.get("schedules", []) if isinstance(sc, dict) else []:
    if x.get("name") == CFG["schedule"]:
        print("    schedule status:", x.get("status"), "(enabled does not mean bound: read the taskflow's scheduleId, L-CDI-334)")
# advertised tools that answered Unknown tool when called (expected FAIL; a PASS means the org gained the tool)
srch = t("catalog search", "cdgccatalogdiscovery", "search_assets", {"query": "Contact"}) or {}
ident = ((srch.get("results") or [{}])[0].get("identity")) if isinstance(srch, dict) else None
if ident:
    t("24 lineage over MCP", "cdgccatalogdiscovery", "get_asset_lineage",
      {"asset_identity": ident, "direction": "upstream", "depth": 2}, expect="FAIL")
    t("10 profiles over MCP", "cdgcdataprofiling", "list_profiles", {"dataAssetId": ident}, expect="FAIL")
(HERE / "mcp_claims.json").write_text(json.dumps(OUT, indent=1), encoding="utf-8")
print("\nall as expected" if all(v["ok"] for v in OUT.values()) else "\nSOME CLAIMS CHANGED: update BUILD.md before the demo")
