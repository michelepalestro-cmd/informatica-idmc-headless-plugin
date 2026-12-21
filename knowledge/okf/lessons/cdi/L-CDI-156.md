---
type: "IDMC Lesson"
title: "Never flip the BigQuery connection to Hybrid mode (4005)"
description: "Switching a BigQuery V2 connection from Simple to Hybrid mode broke all mappings on it."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-156"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never flip the BigQuery connection to Hybrid mode (4005)

Switching a BigQuery V2 connection from Simple to Hybrid mode broke all mappings on it. Keep Simple mode. For JSON columns, declare the fields as STRING instead ([L-CDI-039](../cdi/L-CDI-039.md)).

# Evidence

the flip returned 200 and then every mapping failed with 4005 "Direct Read + Hybrid unsupported"[^evidence]

[^evidence]: Field evidence
