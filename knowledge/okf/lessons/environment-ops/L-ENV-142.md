---
type: "IDMC Lesson"
title: "Dual-environment MCP deployment: per-env files, distinct server names, stdio over ssh"
description: "One codebase serves prod and dev."
tags: ["environment-ops", "pattern"]
x-idmc-id: "L-ENV-142"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Dual-environment MCP deployment: per-env files, distinct server names, stdio over ssh

One codebase serves prod and dev. An env variable selects the environment, and each environment loads only its own env files, so a personal prod credential cannot leak into dev. The MCP server names differ, so two instances coexist in one client without tool confusion, and dev additionally enforces the org guard. Claude Desktop launches the stdio server over `ssh -T` to a cloud VM: no public endpoint and no bearer token to leak. Secrets come from the cloud secret manager through the instance role. Pin `mcp[cli]<2`, because 2.x renamed FastMCP and broke a shared install. With a shared team credential, IDMC startedBy/updatedBy shows the team account for everyone, and per-person attribution lives only in the SSH logs.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
