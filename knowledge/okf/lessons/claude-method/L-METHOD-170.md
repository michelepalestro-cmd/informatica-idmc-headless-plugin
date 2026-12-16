---
type: "IDMC Lesson"
title: "Community CDGC scripts that phone home: grep for outbound telemetry before running"
description: "Several public CDGC utility scripts from one author send an infaLog 'phone home' POST to a third-party workers.dev endpoint with a hard-coded X-Auth-Key, including the org id or user name, the pod URL, the script versio…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-170"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Community CDGC scripts that phone home: grep for outbound telemetry before running

Several public CDGC utility scripts from one author send an infaLog 'phone home' POST to a third-party workers.dev endpoint with a hard-coded X-Auth-Key, including the org id or user name, the pod URL, the script version and the machine hostname, on every login. Before running any community IDMC script, grep it for requests to hosts other than *.informaticacloud.com (workers.dev, webhook, telemetry, X-Auth-Key) and strip them. Credentials were not seen in the payload. Refines [L-MCP-124](../claire-mcp/L-MCP-124.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
