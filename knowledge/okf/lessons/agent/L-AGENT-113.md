---
type: "IDMC Lesson"
title: "One Secure Agent ran 14 mapping-task jobs at once; the next job waited QUEUED"
description: "With 14 mapping tasks running on one agent (one runtime environment, one Data Integration Server), a 15th POST /api/v2/job returned a run id but the job stayed `executionState: QUEUED` in GET /api/v2/activity/activityMo…"
tags: ["agent", "limit"]
x-idmc-id: "L-AGENT-113"
x-idmc-kind: "LIMIT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One Secure Agent ran 14 mapping-task jobs at once; the next job waited QUEUED

With 14 mapping tasks running on one agent (one runtime environment, one Data Integration Server), a 15th POST /api/v2/job returned a run id but the job stayed `executionState: QUEUED` in GET /api/v2/activity/activityMonitor (it is not in activityLog yet) until a running job ended, about 6 minutes later. Runners that keep N lanes busy should leave a slot for control jobs (dictionary loads, reconciliation), or expect those to queue behind the lanes.

# Evidence

activityMonitor: 14 RUNNING on the runtime environment + 1 QUEUED for 6 min, then RUNNING when a lane finished (2026-11-01)[^evidence]

[^evidence]: Field evidence
