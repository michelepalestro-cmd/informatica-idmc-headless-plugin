---
type: "IDMC Lesson"
title: "Suspend, resume or terminate a process instance (documented PUTs)"
description: "`PUT https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/processes/<processId>/suspend` (also `/resume` and `/terminate`) with `IDS-SESSION-ID` returns 204 per the Monitor guide; not exercised here."
tags: ["cai", "route", "405"]
x-idmc-id: "L-CAI-044"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Suspend, resume or terminate a process instance (documented PUTs)

`PUT https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/processes/<processId>/suspend` (also `/resume` and `/terminate`) with `IDS-SESSION-ID` returns 204 per the Monitor guide; not exercised here. An older note advised retrying as POST on 405 because no PUT had been proven in IDMC; that premise is outdated (a PUT is proven on runtime-environment selections), so try the documented PUT first. The Job Management MCP server stops CDI jobs, not CAI instances. Supersedes [L-CAI-111](../cai/L-CAI-111.md).

# Evidence

documented only: Monitor guide p.108 [doc][^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-111](../cai/L-CAI-111.md)
