---
type: "IDMC Lesson"
title: "HTTP verbs do not apply to MCP, and REST is usually richer"
description: "Every MCP call is an HTTP POST of a JSON-RPC body to one server endpoint naming an action; read/write intent lives in the action name, so REST verb matrices do not apply."
tags: ["claire-mcp", "law"]
x-idmc-id: "L-MCP-007"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# HTTP verbs do not apply to MCP, and REST is usually richer

Every MCP call is an HTTP POST of a JSON-RPC body to one server endpoint naming an action; read/write intent lives in the action name, so REST verb matrices do not apply. About 7 of the April 2026 release's 11 actions were thin REST wrappers, and REST was richer (Elasticsearch DSL versus one natural-language string, 1,000 addresses per call versus 1, full activity history versus one job). In July, MCP added two things REST lacked: lineage via get_asset_details and fuzzy identity match via search_master_record. With the 19-server registry and the file-based DQ agent, 'only two' is probably outdated.

# Evidence

Action-by-action comparison[^evidence]

[^evidence]: Field evidence
