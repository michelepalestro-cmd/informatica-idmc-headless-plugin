---
type: "IDMC Lesson"
title: "Guard an expiring BI credential with a canary, a backoff and a timed reminder"
description: "Check one light view every few minutes."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-067"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Guard an expiring BI credential with a canary, a backoff and a timed reminder

Check one light view every few minutes. On failure, first rebind a single small workbook as a canary: if the credential is refused, send a DOWN alert only; if it is accepted but the canary view still fails, back off for 30 minutes; rebind everything only when the canary view passes. Schedule a reminder shortly before the known expiry (the re-add time plus the policy interval, minus about 90 minutes) with a one-tap action that triggers the rebind right after the person re-adds the login, and cool down failed rebinds (2 h) and button presses (30 min). This pairs with [L-ENV-064](../environment-ops/L-ENV-064.md).

# Evidence

A 3-minute cron guard with 12 stubbed branch tests, live across a reboot[^evidence]

[^evidence]: Field evidence
