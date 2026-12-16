---
type: "IDMC Lesson"
title: "After the agent is killed mid-cycle, a CDC job can fail on resume with 'recovery table has more than one entry of type CYCLE_ENTRY': dedupe the identical rows, then resume"
description: "When the Secure Agent host's OOM killer took down a Database Ingestion CDC job (PostgreSQL to BigQuery), the job went awaiting_auto_restart, then failed, and job/resume failed again after about 13 s with DBMIP_20004 'Re…"
tags: ["dbmi-cdc", "gotcha", "DBMIP_20004"]
x-idmc-id: "L-DBMI-058"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After the agent is killed mid-cycle, a CDC job can fail on resume with 'recovery table has more than one entry of type CYCLE_ENTRY': dedupe the identical rows, then resume

When the Secure Agent host's OOM killer took down a Database Ingestion CDC job (PostgreSQL to BigQuery), the job went awaiting_auto_restart, then failed, and job/resume failed again after about 13 s with DBMIP_20004 'Recovery manager failed to initialize ... Internal logic error - recovery table has more than one entry of type CYCLE_ENTRY'. The target's INFORMATICA_CDC_RECOVERY table held byte-identical duplicate rows for that task (one CYCLE_ENTRY and some TABLE_ENTRY rows written twice), so the restart position itself was intact. Fix: copy the table to a backup, then in one transaction replace that TASK_ID's rows with SELECT DISTINCT of them (touch no other task), then POST job/resume: the job stayed running. If the duplicate rows differ (not identical), stop and read them: choosing a restart point is a data decision.

# Evidence

BigQuery target, 10 rows -> 7 distinct for the task; resume running and error-free afterwards (2026-10-19)[^evidence]

[^evidence]: Field evidence
