---
type: "IDMC Lesson"
title: "A v2 mapping task keeps its own copy of the mapping's fixed target object"
description: "GET /api/v2/mttask/<id> lists each non-parameterized target in `parameters[]` (type TARGET) with `targetObject` = '<schema>/TABLE/<table>' and its connection id, copied when the task was created."
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-271"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A v2 mapping task keeps its own copy of the mapping's fixed target object

GET /api/v2/mttask/<id> lists each non-parameterized target in `parameters[]` (type TARGET) with `targetObject` = '<schema>/TABLE/<table>' and its connection id, copied when the task was created. Changing the target object of a mapping that already has run-lane tasks therefore means updating or recreating every dependent task (and an OVERWRITE import may fail while it deploys changes to them). Decide target objects before cloning lanes, or parameterize the target.

# Evidence

Lane task GET showed targetObject on the TARGET parameter (2026-11-01)[^evidence]

[^evidence]: Field evidence
