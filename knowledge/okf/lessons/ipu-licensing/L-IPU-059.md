---
type: "IDMC Lesson"
title: "When the job-cap reset date is unknown, guard on the worst of four windows and fail closed"
description: "A hidden monthly job cap (L-IPU-041) may reset on any of four windows: the calendar month in UTC, the calendar month in the org's timezone (`timezone` in `GET /api/v2/org`), the licence anniversary day, or a rolling 30…"
tags: ["ipu-licensing", "pattern"]
x-idmc-id: "L-IPU-059"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When the job-cap reset date is unknown, guard on the worst of four windows and fail closed

A hidden monthly job cap ([L-IPU-041](../ipu-licensing/L-IPU-041.md)) may reset on any of four windows: the calendar month in UTC, the calendar month in the org's timezone (`timezone` in `GET /api/v2/org`), the licence anniversary day, or a rolling 30 days. A guard that counts only the UTC month can be off by thousands of jobs: in one org the four windows read 2,899, 2,811, 6,774 and 6,774 jobs at the same moment. Take org usage as the maximum over all four. The activity log keeps only about 4 days, so on every run append an hourly-maxima snapshot to your own ledger ([L-IPU-043](../ipu-licensing/L-IPU-043.md)) and merge it, flagging hours nobody observed as estimates, and add the sources the activity log misses: profile run history and catalog jobs filtered by your catalog-source ids ([L-IPU-055](../ipu-licensing/L-IPU-055.md)). Make the pre-run check fail closed: exit non-zero when a read fails, when usage plus the planned jobs would cross a lane's month, day or hour budget or an org-wide pause threshold set below the cap, when a cap-error text ('exceeded your monthly limit') appeared within the block window, or when a login was rejected. At the recent daily pace, project for each window the date it reaches each threshold, and freeze lower-priority tenants of a shared org well before the cap.

# Evidence

The guard ran live against one org: 3,806 log rows in 4 pages, window totals from 2,899 to 6,774; its check returned ALLOWED at 13 lane jobs and BLOCKED, exit 3, in 5 tests (lane day budget, oversized plan, simulated org total over the pause, simulated lane day total, simulated cap-error text)[^evidence]

[^evidence]: Field evidence
