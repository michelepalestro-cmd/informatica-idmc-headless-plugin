---
type: "IDMC Lesson"
title: "Query objects by source-control and publication state through v3 objects q= fields"
description: "`GET /public/core/v3/objects?limit=<n>&skip=<m>&q=<clauses joined by ' and '>` accepts `sourceControl.checkedOutBy==\"<user>\"`, `sourceControl.checkedOutTime>=<ts>`, `sourceControl.lastCheckinBy==\"<user>\"`, `sourceContro…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-113"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Query objects by source-control and publication state through v3 objects q= fields

`GET /public/core/v3/objects?limit=<n>&skip=<m>&q=<clauses joined by ' and '>` accepts `sourceControl.checkedOutBy=="<user>"`, `sourceControl.checkedOutTime>=<ts>`, `sourceControl.lastCheckinBy=="<user>"`, `sourceControl.lastCheckinTime>=<ts>`, `sourceControl.sourceControlled==true`, `sourceControl.hash==<hash>` (a trailing `*` matches a partial hash), `customAttributes.publishedBy=="<user>"`, `customAttributes.publicationDate>=<ts>`, `updatedBy=="<user>"` and `updateTime>=<ts>`, besides `type`, `location` and `tag`. Use them to list everything a user still has checked out before a release, or what changed since the last check-in. Note: the client sends `sourceControl.hash <=`, which looks like a bug, so use `==`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
