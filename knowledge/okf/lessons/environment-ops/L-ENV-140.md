---
type: "IDMC Lesson"
title: "Failure-only Slack monitor that proves its own silence"
description: "A systemd oneshot on a 2-hour timer (`OnUnitActiveSec=2h`, `Persistent=true`, MemoryMax, CPUQuota, NoNewPrivileges) anchors each window to the last successful pass, kept in atomically written state, so late or missed ti…"
tags: ["environment-ops", "pattern", "500"]
x-idmc-id: "L-ENV-140"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Failure-only Slack monitor that proves its own silence

A systemd oneshot on a 2-hour timer (`OnUnitActiveSec=2h`, `Persistent=true`, MemoryMax, CPUQuota, NoNewPrivileges) anchors each window to the last successful pass, kept in atomically written state, so late or missed timers leave no gap. It pages activityLog back to the window start and posts only on failures (with the simplified cause and the parent taskflow) or on jobs running longer than 2 cycles. The team webhook gets alerts only, the owner webhook also gets heartbeat and housekeeping. A daily heartbeat with counts proves the monitor is alive, and a crashed pass posts a failsafe alert and exits non-zero. Failures go to a JSONL ledger deduplicated on taskId:runId (last 500 keys). A weekly digest is built from the ledger plus per-week run counts (the failure-rate denominator) and fires daily until the week has posted.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
