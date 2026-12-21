---
type: "IDMC Lesson"
title: "One live publisher for a shared artifact, with a lock file and a version guard"
description: "For an artifact several sessions change (a BI workbook, a pipeline plan), name ONE live publisher at a time with a LEASE; take a lock file before publishing; announce each publish with the exact version it replaces and…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-074"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One live publisher for a shared artifact, with a lock file and a version guard

For an artifact several sessions change (a BI workbook, a pipeline plan), name ONE live publisher at a time with a LEASE; take a lock file before publishing; announce each publish with the exact version it replaces and make the replace conditional on that version still being live (an updatedAt guard; a concurrent-update rejection is the guard working); post DONE and release. A guardian cron downloads the live artifact, runs the canonical patch chain and republishes only if fixes were reverted, after a quiet period, with no publisher running and no fresh lock file; if any patch fails it never publishes and alerts instead.

# Evidence

Twelve publish rounds without lost edits; guardian runs logged IN SYNC[^evidence]

[^evidence]: Field evidence
