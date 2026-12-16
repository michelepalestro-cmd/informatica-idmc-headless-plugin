---
type: "IDMC Lesson"
title: "Full SQL ELT hygiene: fallback 'Fail Task', table sources (no temp views), a dedicated connection for the custom-query and staging datasets"
description: "The task's fallback option is the v2 session property `Pushdown Optimization Fallback Option` (designer values include `Partial PDO`, the default, and `Fail Task`); set it with the pushdown fields of L-CDI-202 and the s…"
tags: ["cdi", "recipe", "500", "OPT_63375"]
x-idmc-id: "L-CDI-214"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Full SQL ELT hygiene: fallback 'Fail Task', table sources (no temp views), a dedicated connection for the custom-query and staging datasets

The task's fallback option is the v2 session property `Pushdown Optimization Fallback Option` (designer values include `Partial PDO`, the default, and `Fail Task`); set it with the pushdown fields of [L-CDI-202](../cdi/L-CDI-202.md) and the session log reports `OPT_63375 SQL ELT fallback option is set to [Fail Task]`: a run that cannot push down fully then fails instead of silently running partly on the agent, which also keeps a SQL transformation from running once per row. Use table or view objects as sources: the generated SELECT reads them directly and no temporary view is created. A custom-query source (or an SQL override) needs `Allow Temporary View for Pushdown` and creates one view per source in the connection's `Dataset Name for Custom Query` (connParams `datasetNameForCustomQuery`), with a create and a drop statement each (about 0.5-0.6 s apiece, one after another). Give pushdown work its own BigQuery V2 connection (a GET-and-re-POST clone of the working one, with the key re-supplied from where it is stored) whose `datasetNameForCustomQuery` and staging dataset (`datasetNameValue`) are the work dataset, so no temporary object lands in a shared landing dataset. Measured on small data (1 target, ~500 output rows from 5 tables of 80-780 rows, 26 transformations): job time 11-12 s (n=4) of which optimization ~3 s, the pre-SQL TRUNCATE ~1.9 s and the single INSERT ~1.9 s (warehouse execution 1.3-1.6 s, 20-29 slot-seconds); the same logic in agent mode took ~9-11 s, and a partial-pushdown version (5 query-source temp views, joins on the agent) ~29-30 s. On data this small full pushdown is about 3 s slower than agent mode ([L-CDI-203](../cdi/L-CDI-203.md)) and about 2.3 times faster than partial pushdown.

# Evidence

Session logs and activity-log rows of 4 timed runs and 2 validation runs; a dataset census after every run found no temporary object created by the runs; BigQuery job statistics of the TRUNCATE and INSERT jobs (2026-10-04)[^evidence]

[^evidence]: Field evidence
