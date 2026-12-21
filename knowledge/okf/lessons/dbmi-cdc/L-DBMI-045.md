---
type: "IDMC Lesson"
title: "DBMI authoring is a UI wizard because every mi/dbmi REST path 404s"
description: "Early probes of `/saas/public/mi/v2/*`, `/dbmi/v1/tasks`, `/data360/mi/v1/tasks`, `/api/v2/miTask` and `/public/mi/v1/tasks` on the pod host all failed, and `MI_TASK` counted 0, so authoring was recorded as UI-only."
tags: ["dbmi-cdc", "wall"]
x-idmc-id: "L-DBMI-045"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
status: "deprecated"
superseded_by: "/lessons/dbmi-cdc/L-DBMI-001.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI authoring is a UI wizard because every mi/dbmi REST path 404s

Early probes of `/saas/public/mi/v2/*`, `/dbmi/v1/tasks`, `/data360/mi/v1/tasks`, `/api/v2/miTask` and `/public/mi/v1/tasks` on the pod host all failed, and `MI_TASK` counted 0, so authoring was recorded as UI-only. Every probe had used the platform host; DBMI answers on `<pod>-ing`. Was believed 2026-07-04 to 2026-07-25; overturned by [L-DBMI-001](../dbmi-cdc/L-DBMI-001.md).

# Evidence

404s on the platform host (2026-07-04 to 2026-07-25)[^evidence]

[^evidence]: Field evidence
