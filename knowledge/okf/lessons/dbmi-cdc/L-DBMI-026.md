---
type: "IDMC Lesson"
title: "Deletes replicate: purge test rows at the source and the CDC copy follows"
description: "Source row deletes are applied to the CDC target, so purging test records at the source (after archiving them) also cleans the CDC dataset and any views over it; no separate warehouse cleanup is needed."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Deletes replicate: purge test rows at the source and the CDC copy follows

Source row deletes are applied to the CDC target, so purging test records at the source (after archiving them) also cleans the CDC dataset and any views over it; no separate warehouse cleanup is needed.

# Evidence

CDC dataset clean after a source purge (2026-09-26)[^evidence]

[^evidence]: Field evidence
