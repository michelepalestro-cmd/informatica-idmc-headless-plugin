---
type: "IDMC Lesson"
title: "Live-stack changes in a demo week: windows, rollback tags, freeze, rehearsal"
description: "When several sessions share a live stack, announce each rebuild window on the tracker, tag the previous image as a rollback tag and roll back automatically if the new container is unhealthy, and propose a change freeze…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-075"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Live-stack changes in a demo week: windows, rollback tags, freeze, rehearsal

When several sessions share a live stack, announce each rebuild window on the tracker, tag the previous image as a rollback tag and roll back automatically if the new container is unhealthy, and propose a change freeze (no rebuilds, restarts, proxy or gateway edits) from two hours before a demo until it ends. Before the demo run one rehearsal command that exercises every hop and cleans up after itself, a real-browser smoke of each public surface (0 console errors, 0 failed requests) and a monitor that alerts on DOWN and RECOVERED. For headless IDMC demos, stage the slow parts (a new agent's engines can take more than 30 minutes) and run only the headless moments live. Zero preparation for the person presenting: Claude runs and undoes every switch (freezes, rebuilds, forced lanes, fast modes), and a pre-demo checklist for them is a defect; raise only a real external wall that only they can clear (for example a BI login that expires on a known policy), with its exact time and the one-time permanent fix. After any change of instructions or wording, grep every copy (runbook, UI strings, status lines, tracker pages): one rewording missed three places. Never trade live behaviour for cost without saying so (a longer lane gap silently broke the live record-to-governed moment), and keep internal items out of their summary.

# Evidence

Services rebuilt with 10-30 s restarts and no regressions; rehearsal 28/28 and smoke 16/16; three stale copies found after a rewording, and a broken live moment traced to a cost-saving gap and reverted (2026-09-30)[^evidence]

[^evidence]: Field evidence
