---
type: "IDMC Lesson"
title: "Data Gateway tuning properties for 'Query the data' (documented)"
description: "In Administrator > Runtime Environments, the Data Gateway Service takes APP_CFG properties `idmc_dgs_connectionPoolMaxSize` (default 100, range 10-1000), `idmc_dgs_connectionPoolCacheExpiryDuration` (30 minutes, 10-120)…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-115"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Gateway tuning properties for 'Query the data' (documented)

In Administrator > Runtime Environments, the Data Gateway Service takes APP_CFG properties `idmc_dgs_connectionPoolMaxSize` (default 100, range 10-1000), `idmc_dgs_connectionPoolCacheExpiryDuration` (30 minutes, 10-120) and `idmc_dgs_queryExecutionTimeout` (default 60 s, minimum 1). A slow warehouse view can fail in CLAIRE before it fails anywhere else: raise the timeout on the agent before blaming the prompt. Python for generated cleansing code takes `python_enabled=true` (optional `idmc_dgs_pythonHome`) with Pandas and PyArrow installed ([L-MCP-109](../claire-mcp/L-MCP-109.md)).

# Evidence

Vendor data-exploration prerequisites page (June 2026); the 60 s timeout was not hit by a window query over about 1,800 rows[^evidence]

[^evidence]: Field evidence
