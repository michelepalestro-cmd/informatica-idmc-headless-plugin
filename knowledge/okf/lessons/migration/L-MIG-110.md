---
type: "IDMC Lesson"
title: "Compare asset versions is POST /public/core/v3/compare/<objectId> with source/destination = commit hash or CURRENT-VERSION"
description: "`POST /public/core/v3/compare/<objectId>` with body `{\"source\":\"<old commit hash | CURRENT-VERSION>\",\"destination\":\"<new commit hash | CURRENT-VERSION>\",\"outputFormat\":\"JSON\"|\"TEXT\"}`."
tags: ["migration", "route"]
x-idmc-id: "L-MIG-110"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Compare asset versions is POST /public/core/v3/compare/<objectId> with source/destination = commit hash or CURRENT-VERSION

`POST /public/core/v3/compare/<objectId>` with body `{"source":"<old commit hash | CURRENT-VERSION>","destination":"<new commit hash | CURRENT-VERSION>","outputFormat":"JSON"|"TEXT"}`. Use the literal `CURRENT-VERSION` for an uncommitted working copy. The KB lists `compare` among the GET routes without an id or body; this client sends a POST with the object id in the path. Conflicts with [L-MIG-097](../migration/L-MIG-097.md): probe before relying on either.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
