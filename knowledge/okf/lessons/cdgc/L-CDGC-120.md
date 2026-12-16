---
type: "IDMC Lesson"
title: "Scans can only be triggered from the UI: the ccgf-auth-pep 500 is a platform auth bug"
description: "A Bearer-only run call answered 500 'Login sessionID is missing' and was read as a platform fault, so scans were said to be UI-only (a later note also claimed no REST scan or profile trigger exists)."
tags: ["cdgc", "wall", "500"]
x-idmc-id: "L-CDGC-120"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-034.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scans can only be triggered from the UI: the ccgf-auth-pep 500 is a platform auth bug

A Bearer-only run call answered 500 'Login sessionID is missing' and was read as a platform fault, so scans were said to be UI-only (a later note also claimed no REST scan or profile trigger exists). The 500 came from a missing header and an empty capabilityNames. Was believed 2026-06-27 to 2026-07-25; overturned by [L-CDGC-034](../cdgc/L-CDGC-034.md) (Run a scan: POST data360/executable/v1/catalogsource/<id> with a non-empty capabilityNames).

# Evidence

Was believed 2026-06-27 to 2026-07-25; overturned 2026-06-28 by L-CDGC-034[^evidence]

[^evidence]: Field evidence
