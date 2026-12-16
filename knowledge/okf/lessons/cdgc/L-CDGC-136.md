---
type: "IDMC Lesson"
title: "readyToRun=false blocks catalog-source creation until a support ticket clears it"
description: "Create 500'd on runtime-environment validation while readyToRun was false."
tags: ["cdgc", "error"]
x-idmc-id: "L-CDGC-136"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-28"}]
stale_after: "2026-10-26"
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-022.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# readyToRun=false blocks catalog-source creation until a support ticket clears it

Create 500'd on runtime-environment validation while readyToRun was false. Scans were never blocked, and creates validated once IDS-SESSION-ID was sent. Was believed 2026-06-27; overturned by [L-CDGC-022](../cdgc/L-CDGC-022.md) (Create validates the runtime environment; readyToRun=false never blocked scans).

# Evidence

Was believed 2026-06-27; overturned 2026-06-28 by L-CDGC-022[^evidence]

[^evidence]: Field evidence
