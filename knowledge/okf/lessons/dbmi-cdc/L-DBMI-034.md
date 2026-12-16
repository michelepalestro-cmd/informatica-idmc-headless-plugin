---
type: "IDMC Lesson"
title: "Give DBMI its own BigQuery connection and probe the private-key format per engine"
description: "On one pod the CDI BigQuery V2 connector accepted the service-account key only without its header lines, while DBMI's Simba driver rejected that form with '[Simba] Invalid PKCS#8 data' and accepted a PEM form."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-034"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Give DBMI its own BigQuery connection and probe the private-key format per engine

On one pod the CDI BigQuery V2 connector accepted the service-account key only without its header lines, while DBMI's Simba driver rejected that form with '[Simba] Invalid PKCS#8 data' and accepted a PEM form. Keep one BigQuery connection per consumer (a CDI one and a DBMI-only one) and find each format with a probe loop: set the key (v2 GET, edit `connParams.privateKey`, POST back), run `GET /api/v2/connection/test/<connId>`, then `task/deploy` and poll; keep the first form that passes both. Never paste a key with raw newlines into a hand-written JSON string.

# Evidence

five key forms tested against both consumers; no single form passed both on that pod (2026-09-28)[^evidence]

[^evidence]: Field evidence
