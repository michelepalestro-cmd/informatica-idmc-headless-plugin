---
type: "IDMC Lesson"
title: "Ingest Person records with fullName, sourceRecordCount and an integer trustScore"
description: "The early field map sent `fullName` and `sourceRecordCount` and treated `trustScore` as a number."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-061"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-019.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ingest Person records with fullName, sourceRecordCount and an integer trustScore

The early field map sent `fullName` and `sourceRecordCount` and treated `trustScore` as a number. `fullName` is computed (send `firstName` and `lastName`), `sourceRecordCount` is not in the model (400), and `trustScore` must be a string. Was believed 2026-07-05 to 2026-07-08; overturned by [L-MDM-019](../mdm/L-MDM-019.md).

# Evidence

dry-run field map (2026-07-05)[^evidence]

[^evidence]: Field evidence
