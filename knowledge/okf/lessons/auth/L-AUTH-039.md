---
type: "IDMC Lesson"
title: "Automation holding a stale password re-locks the account right after every unlock"
description: "Cron pollers, health checks and helper scripts that log in every few minutes with a stale stored password re-lock the account immediately after each unlock."
tags: ["auth", "error"]
x-idmc-id: "L-AUTH-039"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-18"}]
stale_after: "2026-12-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Automation holding a stale password re-locks the account right after every unlock

Cron pollers, health checks and helper scripts that log in every few minutes with a stale stored password re-lock the account immediately after each unlock. Correct the password in every config the automation reads, pause or fix the pollers, then ask for one unlock; with the stored copies corrected the unlock holds. One source adds that a poller holding the correct password cannot cause a lock; a later report attributes a lock to login volume alone ([L-AUTH-040](../auth/L-AUTH-040.md)), so keep login volume low either way.

# Evidence

IDS_086 persisted until the stored password was corrected and one unlock issued; the next v3 login worked (2026-08-18)[^evidence]

[^evidence]: Field evidence
