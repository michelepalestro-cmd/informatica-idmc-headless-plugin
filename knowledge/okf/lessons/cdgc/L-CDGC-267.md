---
type: "IDMC Lesson"
title: "DELETE catalog content by reference id; BT- system terms cannot be deleted"
description: "DELETE .../data360/content/v1/assets/<referenceId>?scheme=external removes imported assets; a wipe script skips externalIds starting BT- (terms managed by the platform that cannot be deleted through the API), sleeps 15…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-267"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DELETE catalog content by reference id; BT- system terms cannot be deleted

DELETE .../data360/content/v1/assets/<referenceId>?scheme=external removes imported assets; a wipe script skips externalIds starting BT- (terms managed by the platform that cannot be deleted through the API), sleeps 15 s on 429, and treats a timeout as processed but confirms with a verification search. Pair it with a search afterwards, since deletes can report success while the asset stays. Refines [L-CDGC-059](../cdgc/L-CDGC-059.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
