---
type: "IDMC Lesson"
title: "Select what to delete by owning agent or runtime, never by name"
description: "Names mislead: a task named like one program can belong to another."
tags: ["org-cleanup", "law"]
x-idmc-id: "L-CLEAN-020"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Select what to delete by owning agent or runtime, never by name

Names mislead: a task named like one program can belong to another. Build the delete list from the runtime environment or agent each task runs on, keep an explicit denylist of what to keep, re-check each object's binding immediately before deleting it (other sessions may be creating assets meanwhile), and verify that the kept program still works after each wave.

# Evidence

kept program verified intact after each delete wave while a peer added objects (2026-08-19/20)[^evidence]

[^evidence]: Field evidence
