---
type: "IDMC Lesson"
title: "Every import gives a new taskflow or rule specification a new id: look it up again before you wire it"
description: "The id sent in the package is not the id the org stores for a new object."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-138"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every import gives a new taskflow or rule specification a new id: look it up again before you wire it

The id sent in the package is not the id the org stores for a new object. Read it back with `POST /public/core/v3/lookup` (path and type), then use it in the job definition, the mapping or the entity. Wiring the sent id gives a job that points at nothing.

# Evidence

Cloned taskflows and new rule specifications read back under other ids than those sent (2026-12-23/24)[^evidence]

[^evidence]: Field evidence
