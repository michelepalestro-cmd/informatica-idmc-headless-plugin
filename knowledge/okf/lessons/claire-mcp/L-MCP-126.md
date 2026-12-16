---
type: "IDMC Lesson"
title: "A BigQuery connection the Data Gateway cannot open slows the 'Query the data' calls of its whole project"
description: "The Data Gateway tries the org's BigQuery V2 connections for a table's project one after another and runs the SQL on the first one it can open (L-MCP-125), and it needs the full PEM in privateKey while the CDI connector…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-126"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A BigQuery connection the Data Gateway cannot open slows the 'Query the data' calls of its whole project

The Data Gateway tries the org's BigQuery V2 connections for a table's project one after another and runs the SQL on the first one it can open ([L-MCP-125](../claire-mcp/L-MCP-125.md)), and it needs the full PEM in privateKey while the CDI connector on some pods needs the header-less body ([L-CONN-035](../connections/L-CONN-035.md)). Every connection of that project whose key the gateway cannot open is one more failed attempt before the query runs: in the traces each failure took 1.3 to 3.5 s, and a request days later tried the same failing connection again, so the delay repeats (whether a warm pool ever skips it was not measured). Adding a CDI-only BigQuery connection for a project therefore slows the data prompts of every catalog source in that project, including other teams' sources. Give any connection that points at the project the gateway's key form, or keep CDI-only connections pointed at another project, and read the gateway log after adding one: count the 'Error occurred while creating connection' lines before the 'SQL [...] and Connection ID' line.

# Evidence

Two gateway traces of 'Query the data' on one project, days apart: one unopenable connection tried before the working one, then two; each failed attempt took 1.3-3.5 s before the next connection was tried (2026-10-01, 2026-10-04)[^evidence]

[^evidence]: Field evidence
