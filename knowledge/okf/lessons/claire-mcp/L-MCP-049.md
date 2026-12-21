---
type: "IDMC Lesson"
title: "REST versus MCP: choose per capability"
description: "Prefer MCP for natural-language catalog search, lineage (get_asset_details), fuzzy identity match (searchcustomer), the file-based CLAIRE DQ agent (MCP-only) and conversational run/monitor."
tags: ["claire-mcp", "decision"]
x-idmc-id: "L-MCP-049"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REST versus MCP: choose per capability

Prefer MCP for natural-language catalog search, lineage (get_asset_details), fuzzy identity match (searchcustomer), the file-based CLAIRE DQ agent (MCP-only) and conversational run/monitor. Prefer REST for bulk or history (Elasticsearch DSL, 1,000 addresses per call, full activity logs), package-based authoring, DBMI deploy and CAI publish (no MCP verb), Data Profiling profiles and dictionaries (no MCP server), schedules and metering exports. Both sides offer connections, runtime-environment selections, glossary and classification writes, users and roles, and export/import.

# Evidence

The REST-versus-MCP delta (2026-07-25) updated with the 19-server registry (2026-09-23)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-078](../claire-mcp/L-MCP-078.md)
