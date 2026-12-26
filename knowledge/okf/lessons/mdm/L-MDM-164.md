---
type: "IDMC Lesson"
title: "Saving the business entity can drop its link to the match model, and the match job then fails with 'BusinessEntity ... is not valid'"
description: "A match job that worked fails after a save of the entity through the metadata API when the saved body lacks the setting that says a match configuration is attached (matchConfigReferred)."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-164"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Saving the business entity can drop its link to the match model, and the match job then fails with 'BusinessEntity ... is not valid'

A match job that worked fails after a save of the entity through the metadata API when the saved body lacks the setting that says a match configuration is attached (matchConfigReferred). Read the entity back after each save and compare that setting. Keep a second test copy of the entity whose match rules are never touched.

# Evidence

Seen on one test entity; a second copy with the setting ran its jobs (2026-12-25)[^evidence]

[^evidence]: Field evidence
