---
type: "IDMC Lesson"
title: "Ingress, match/merge and other MDM job runs have no public route"
description: "`/data360/ingress/api/v1/jobs` returns 404 on GET and POST, and 11 job and flow shapes plus 5 x360 and config shapes (`/mdm/.../job`, `/business-entity/.../match`, `/cmx/.../match` and others) returned 404 although `exe…"
tags: ["mdm", "wall", "404"]
x-idmc-id: "L-MDM-016"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-133.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ingress, match/merge and other MDM job runs have no public route

`/data360/ingress/api/v1/jobs` returns 404 on GET and POST, and 11 job and flow shapes plus 5 x360 and config shapes (`/mdm/.../job`, `/business-entity/.../match`, `/cmx/.../match` and others) returned 404 although `execute.mdm.flows`, `manage.mdm.jobs` and `view.mdm.x360` were granted. Running match and merge, ingress and reindex jobs is a Business 360 Console action. An ingested record lands as a source record; the master record does not re-survive until a job runs.

# Evidence

404 on every job and flow shape (2026-07-09 and 2026-07-26)[^evidence]

[^evidence]: Field evidence
