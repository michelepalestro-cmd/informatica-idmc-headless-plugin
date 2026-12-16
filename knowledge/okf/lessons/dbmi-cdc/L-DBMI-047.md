---
type: "IDMC Lesson"
title: "DBMI deploy and run have no public REST verb"
description: "A 26-probe matrix (mftsaas jobs and deploy variants, `/dbmi/api/v1/tasks/<id>/deploy` without the `public` segment, v3 objects deploy/activate/publish, disServiceController) found no deploy handler, and on one agent bui…"
tags: ["dbmi-cdc", "wall"]
x-idmc-id: "L-DBMI-047"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
status: "deprecated"
superseded_by: "/lessons/dbmi-cdc/L-DBMI-003.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI deploy and run have no public REST verb

A 26-probe matrix (mftsaas jobs and deploy variants, `/dbmi/api/v1/tasks/<id>/deploy` without the `public` segment, v3 objects deploy/activate/publish, disServiceController) found no deploy handler, and on one agent build the task GET surface answered 'No static resource'. The verb lives at `/dbmi/public/api/v2/task/deploy/<taskId>` on `<pod>-ing`; the probes missed the `public` segment or used the wrong host or header. Was believed 2026-09-22 to 2026-09-23; overturned by [L-DBMI-003](../dbmi-cdc/L-DBMI-003.md).

# Evidence

20x 404 and 6x login-HTML 200 in the probe matrix (2026-09-22); 'No static resource' (2026-09-23)[^evidence]

[^evidence]: Field evidence
