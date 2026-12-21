---
type: "IDMC Lesson"
title: "DBMI tasks have no delete API; delete them in the Explore UI"
description: "A dead DBMI task was first removed through the Explore UI by browser automation because no delete API was known."
tags: ["org-cleanup", "wall"]
x-idmc-id: "L-CLEAN-033"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
status: "deprecated"
superseded_by: "/lessons/org-cleanup/L-CLEAN-005.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI tasks have no delete API; delete them in the Explore UI

A dead DBMI task was first removed through the Explore UI by browser automation because no delete API was known. The Explore UI itself calls FRS `BaseEntities('<id>')` DELETE, which works headless. Was believed 2026-09-25 to 2026-09-26; overturned by [L-CLEAN-005](../org-cleanup/L-CLEAN-005.md).

# Evidence

UI delete of a dead task (2026-09-25/26)[^evidence]

[^evidence]: Field evidence
