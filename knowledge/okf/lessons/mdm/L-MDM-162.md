---
type: "IDMC Lesson"
title: "An ingress job files every row under its own source system"
description: "A sourceSystem column in the file is ignored: rows of three sources all landed under the job's Source_System, so source ranking could not work."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-162"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An ingress job files every row under its own source system

A sourceSystem column in the file is ignored: rows of three sources all landed under the job's Source_System, so source ranking could not work. Run one job, or one run, per source.

# Evidence

entity-member showed the default system for all three rows (2026-12-24)[^evidence]

[^evidence]: Field evidence
