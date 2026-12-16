---
type: "IDMC Lesson"
title: "Clones in a shared org can land in another user's project: search by exact type and id before calling them lost"
description: "Processes authored by clone sat in the project of the user who owned the clone source, and audits that looked only in the expected folder, or used a wrong type name (which returns 0 rather than an error), reported them…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-028"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clones in a shared org can land in another user's project: search by exact type and id before calling them lost

Processes authored by clone sat in the project of the user who owned the clone source, and audits that looked only in the expected folder, or used a wrong type name (which returns 0 rather than an error), reported them missing. Query `GET /public/core/v3/objects?q=type=='PROCESS'` without a folder filter, confirm by id, then move them.

# Evidence

5 processes found in another user's project and moved with ids preserved (2026-09-24)[^evidence]

[^evidence]: Field evidence
