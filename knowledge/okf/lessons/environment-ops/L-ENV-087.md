---
type: "IDMC Lesson"
title: "Serve IDMC-built warehouse tables to Salesforce Data 360 by Zero Copy: what is live, what an integration user can run, what stays UI-only"
description: "Data 360 (Data Cloud) reads IDMC's governed BigQuery tables in place through a Zero Copy BigQuery connection, with no copy pipeline: data lake object counts matched BigQuery on every change over 21 minutes of live traff…"
tags: ["environment-ops", "pattern", "400", "403"]
x-idmc-id: "L-ENV-087"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Serve IDMC-built warehouse tables to Salesforce Data 360 by Zero Copy: what is live, what an integration user can run, what stays UI-only

Data 360 (Data Cloud) reads IDMC's governed BigQuery tables in place through a Zero Copy BigQuery connection, with no copy pipeline: data lake object counts matched BigQuery on every change over 21 minutes of live traffic (18 of 18 changes, including deletes and a row-count drop), and a new record was queryable in Data 360 about 1-2 minutes after it landed. Create the connection through `/ssot/connections` with `connectorType` in upper case (`BIGQUERY`; any other casing returns 400 'not supported'; `GET /ssot/connections?connectorType=BIGQUERY` lists it), and check counts headless with `POST /ssot/query-sql` and `{"sql": "SELECT COUNT(*) FROM <object>__dll"}`. For an API-only integration user, `FUNCTIONALITY_NOT_ENABLED` on `/ssot/*` meant the user lacked the Data Cloud permission set; with it, identity resolution runs with `POST /ssot/identity-resolutions/<rulesetId>/actions/run-now` (200; a run took about 30 min), but segment create and publish-now, schedule changes and data-stream runs returned FUNCTIONALITY_NOT_ENABLED or 403 (they need a Data Cloud admin or the UI), a manual calculated-insight run returned 400, and stream activation was UI-only. Segment lists refresh only on publish, on their own schedule (for example every 12 h), and a segment without a schedule keeps its old count, so showing which records a segment holds needs the publish timing, not a pipeline speed-up. A segment that needs history the CRM no longer keeps (a retention window, [L-CONN-088](../connections/L-CONN-088.md)) publishes 0: segment on a warehouse-computed field instead. Read segment and activation counts back into the warehouse with a small IDMC or REST job if dashboards need them.

# Evidence

Connection created and read back; DLO counts equal to BigQuery on 18 of 18 changes and at repeated checks; run-now 200 and completed in about 30 min; segment publish refused for the integration user; one unscheduled segment kept a 3-day-old count (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
