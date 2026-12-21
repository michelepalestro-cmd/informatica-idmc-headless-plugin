---
type: "IDMC Lesson"
title: "Alert hygiene for IDMC-fed warehouses: SLAs match the load schedule, stalls are gated on a heartbeat table, volume drops need a floor"
description: "On IDMC-fed warehouses most alert noise came from the design of the alert rules, not from outages."
tags: ["environment-ops", "pattern"]
x-idmc-id: "L-ENV-077"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Alert hygiene for IDMC-fed warehouses: SLAs match the load schedule, stalls are gated on a heartbeat table, volume drops need a floor

On IDMC-fed warehouses most alert noise came from the design of the alert rules, not from outages. (1) Derive each freshness SLA from the schedule of the job that loads the table, plus slack: a daily load needs about 26 h, not 90 min. (2) A 'no new rows' stall alert across every table pages constantly on tables that are naturally quiet: page only on one or two heartbeat tables that always move while the source application is alive (logins, an audit log), and keep per-table recency as dashboard data. (3) Volume-drop alerts must exclude tables drained by design (processed-event queues, steward or candidate queues) and require a minimum previous count (for example >= 50), so a 1 -> 0 change on a tiny table does not fire; keep append-only fact tables in scope. (4) Tables that are empty at the source report NO_ACTIVITY ([L-DQ-059](../dq-profiling/L-DQ-059.md)). (5) History and snapshot tables need their own scheduled writer: a row-count history INSERT wired into no production schedule froze for a week and fired hourly staleness criticals. (6) Inventory every alert channel (the BI tool's alerting plus any direct emailers inside collector scripts) and fix each at its source rather than muting it; state-dedupe direct emailers (mail only when the red set changes, then one RECOVERED message). In Grafana read the live firing state with `GET /api/prometheus/grafana/api/v1/rules`, and edit file-provisioned rules in the rules file ([L-ENV-056](../environment-ops/L-ENV-056.md), [L-METHOD-108](../claude-method/L-METHOD-108.md)).

# Evidence

After root-cause fixes, with nothing muted, 20 of 20 alert rules and all 5 direct emailers were green; the causes were a mismatched SLA, an unscheduled history writer, empty-source and quiet-table false positives, and volume alerts on drained queues[^evidence]

[^evidence]: Field evidence
