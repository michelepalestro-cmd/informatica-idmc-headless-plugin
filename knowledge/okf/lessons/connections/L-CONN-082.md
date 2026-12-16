---
type: "IDMC Lesson"
title: "The BigQuery privateKey can be sent as the stripped base64 body everywhere"
description: "Stripped base64 (no BEGIN/END lines) passed CDI on one pod, so it was taken as sufficient."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-082"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-035.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The BigQuery privateKey can be sent as the stripped base64 body everywhere

Stripped base64 (no BEGIN/END lines) passed CDI on one pod, so it was taken as sufficient. The Data Gateway rejected it there with 'Invalid PKCS#8 data'. Was believed 2026-09-22 to 2026-09-23; overturned by [L-CONN-035](../connections/L-CONN-035.md).

# Evidence

Gateway failures until 2026-09-25[^evidence]

[^evidence]: Field evidence
