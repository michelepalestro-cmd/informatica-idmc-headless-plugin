---
type: "IDMC Lesson"
title: "BigQuery query-source temp views: concurrent runs collide on the Temp_View<epoch-ms> name, and failed or stopped runs leave them behind"
description: "When a mapping with a BigQuery V2 query (custom SQL) source fails or is stopped, the connector's temporary view (`Temp_View<epoch-ms>`, created in the connection's dataset) stays behind."
tags: ["cdi", "gotcha", "404", "409"]
x-idmc-id: "L-CDI-160"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery query-source temp views: concurrent runs collide on the Temp_View<epoch-ms> name, and failed or stopped runs leave them behind

When a mapping with a BigQuery V2 query (custom SQL) source fails or is stopped, the connector's temporary view (`Temp_View<epoch-ms>`, created in the connection's dataset) stays behind. The name comes from a millisecond timestamp, so two DTMs that reach that step in the same millisecond collide: one fails with 409 'Already Exists', and the other's cleanup DELETE gets 404 although it has already written its rows, which stops a staged lane on a run that mostly succeeded. It is rare (1 in about 1,717 task runs at concurrency 4) but appears exactly when you raise concurrency: treat `temp_view[0-9]+` with 409 or 404 as transient and re-run the task once after about 20 s ([L-CDI-205](../cdi/L-CDI-205.md); it gets a new timestamp, and a truncate-load is idempotent), optionally with a 1-2 s start jitter between the tasks of one stage; never retry a quota error. List and drop leftover `Temp_View*` views after aborted runs and before catalog rescans: they otherwise pile up, get cataloged and appear in CLAIRE lineage answers ([L-CDGC-149](../cdgc/L-CDGC-149.md)).

# Evidence

An orphan view dropped after a hung run (2026-09-29); one collision in about 1,717 staged runs at concurrency 4 with 409 and 404 in the two session logs; a catch-up ran 16 of 16 tasks in 113 s and the lanes stayed green after the one-shot retry (2026-09-29/30)[^evidence]

[^evidence]: Field evidence
