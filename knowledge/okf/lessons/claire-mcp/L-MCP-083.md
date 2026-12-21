---
type: "IDMC Lesson"
title: "FastMCP 2.14 mounted proxies list every upstream on every tools/call: cache each proxy's tool inventory"
description: "In FastMCP 2.14, `tools/call` runs `get_tool(key)`, which calls `get_tools()` across all mounted servers, and each proxy's tool manager opens a fresh upstream session to list its tools."
tags: ["claire-mcp", "perf"]
x-idmc-id: "L-MCP-083"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# FastMCP 2.14 mounted proxies list every upstream on every tools/call: cache each proxy's tool inventory

In FastMCP 2.14, `tools/call` runs `get_tool(key)`, which calls `get_tools()` across all mounted servers, and each proxy's tool manager opens a fresh upstream session to list its tools. Middleware `on_list_tools` never sees this path, so a middleware cache speeds up `tools/list` but not calls. With 13 upstreams every call cost about 26 s, even for a local SQL tool. Wrap each proxy's `_tool_manager.get_tools` in a TTL cache (300 s, failures not cached): tools/list then takes 0.6 s after one fill per restart, a local tool call 0.3 s and a vendor tool call about 3 s.

# Evidence

measured on a side-by-side test container: ~26 s per call before, 0.3 s (local tool) and ~3 s (vendor tool) after; tools/list 0.6 s after one fill (2026-09-30)[^evidence]

[^evidence]: Field evidence
