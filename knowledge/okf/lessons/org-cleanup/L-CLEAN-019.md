---
type: "IDMC Lesson"
title: "An FRS PATCH of a document's `customAttributes` returns 204 and changes nothing"
description: "Read back every write; a 204 from FRS is not proof that anything changed."
tags: ["org-cleanup", "gotcha"]
x-idmc-id: "L-CLEAN-019"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An FRS PATCH of a document's `customAttributes` returns 204 and changes nothing

Read back every write; a 204 from FRS is not proof that anything changed.

# Evidence

read-back after the 204 (2026-09-28)[^evidence]

[^evidence]: Field evidence
