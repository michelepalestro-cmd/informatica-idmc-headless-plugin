---
type: "IDMC Lesson"
title: "Never delete on an inventory verdict alone: refute orphanhood, then stage the removal"
description: "Try to refute every 'orphan' label (code and pipeline SQL, dashboards, IDMC tasks, freshness metadata); in one audit 37 of 90 orphans were refuted."
tags: ["org-cleanup", "process"]
x-idmc-id: "L-CLEAN-024"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never delete on an inventory verdict alone: refute orphanhood, then stage the removal

Try to refute every 'orphan' label (code and pipeline SQL, dashboards, IDMC tasks, freshness metadata); in one audit 37 of 90 orphans were refuted. Then stage the removal: quarantine (rename and revoke writes), soak (for example 7 days, confirming no writer repopulates it), archive, and drop, each drop approved separately; exclude anything that serves an app. 100%-NULL columns on connected tables are unpopulated, not dead.

# Evidence

37 false positives caught before any delete (2026-07-05)[^evidence]

[^evidence]: Field evidence
