---
type: "IDMC Lesson"
title: "Objects authored headless in a shared org disappear within a day"
description: "A read-only scan found none of 13 clone-authored objects (9 DBMI tasks, 4 CAI processes) and concluded that authoring in a shared org is not durable."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-068"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-055.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Objects authored headless in a shared org disappear within a day

A read-only scan found none of 13 clone-authored objects (9 DBMI tasks, 4 CAI processes) and concluded that authoring in a shared org is not durable. The scan used the wrong type name, and some objects sat in another user's project. Was believed 2026-09-23 to 2026-09-24 03:00Z; overturned by [L-MIG-055](../migration/L-MIG-055.md).

# Evidence

v3 type scans returned none of the 13 (2026-09-23/24)[^evidence]

[^evidence]: Field evidence
