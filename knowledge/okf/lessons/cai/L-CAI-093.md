---
type: "IDMC Lesson"
title: "Data Integration taskflows publish through a different path from CAI processes"
description: "Data Integration taskflows do not use the CAI designer publish service: they were created and published (`publicationStatus=published` read back) while CAI first publish was broken."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-093"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Integration taskflows publish through a different path from CAI processes

Data Integration taskflows do not use the CAI designer publish service: they were created and published (`publicationStatus=published` read back) while CAI first publish was broken. The reverse also holds: API-created or FRS-copied advanced taskflows failed to publish (`AvrEntryNotFoundFault`, "File format was not recognized") while CAI assets published fine.

# Evidence

taskflow published during the CAI regression (2026-07-09); advanced-taskflow publish failures (2026-09-25)[^evidence]

[^evidence]: Field evidence
