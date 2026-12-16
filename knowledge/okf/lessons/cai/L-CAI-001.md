---
type: "IDMC Lesson"
title: "Publish CAI assets headless with POST /active-bpel/asset/v1/publish on the -cai host"
description: "`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/publish` with headers `INFA-SESSION-ID: <v3 session>`, `Accept: application/vnd.api+json` and `Content-Type: application/vnd.api+json` and body…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-001"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Publish CAI assets headless with POST /active-bpel/asset/v1/publish on the -cai host

`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/publish` with headers `INFA-SESSION-ID: <v3 session>`, `Accept: application/vnd.api+json` and `Content-Type: application/vnd.api+json` and body `{"data":{"type":"publish","attributes":{"assetPaths":["Explore/<project>/<folder>/<name>.PROCESS.xml"]}}}` returns 202 with the publish job id in `data.id`. The same call publishes service connectors (`.AI_SERVICE_CONNECTOR.xml`), app connections (`.AI_CONNECTION.xml`) and guides (`.GUIDE.xml`), including assets that an import package created. It is a documented vendor resource (Invoke guide ch.3), not a bypass. Supersedes [L-CAI-097](../cai/L-CAI-097.md) and [L-CAI-098](../cai/L-CAI-098.md).

# Evidence

202 plus job id and item state SUCCESS, then live invokes: 4 processes on 2026-07-09, a 9/9 migration wave on 2026-09-28[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-097](../cai/L-CAI-097.md)
* [L-CAI-098](../cai/L-CAI-098.md)
