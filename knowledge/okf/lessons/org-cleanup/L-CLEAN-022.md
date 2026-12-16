---
type: "IDMC Lesson"
title: "Remove one application's whole footprint in dependency order"
description: "Export with dependencies first; unbind its schedule; delete its taskflow; remove its tasks from any shared taskflow (GET the workflow, filter `tasks[]`, POST it back); delete its mapping tasks by v2 id; unpublish, then…"
tags: ["org-cleanup", "process"]
x-idmc-id: "L-CLEAN-022"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Remove one application's whole footprint in dependency order

Export with dependencies first; unbind its schedule; delete its taskflow; remove its tasks from any shared taskflow (GET the workflow, filter `tasks[]`, POST it back); delete its mapping tasks by v2 id; unpublish, then FRS-delete, its CAI processes; stop and undeploy, then FRS-delete, its DBMI tasks; delete its profiles, glossary domain and terms, and catalog source (purge now, definition later in the UI); delete its connections last, after a used-by check. Off-platform, comment out its IDMC cron jobs (with an undo file), switch its app-side calls off and label it honestly, then verify at the next scheduled slots that no run of it happened on any agent.

# Evidence

zero runs of the removed app on either agent at the next scheduled slots (2026-09-29)[^evidence]

[^evidence]: Field evidence
