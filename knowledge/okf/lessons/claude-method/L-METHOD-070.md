---
type: "IDMC Lesson"
title: "Lockout avoidance across a fleet: one designated session, one attempt, one shared cache"
description: "Failed IDMC logins from every session and tool count against the same account; about six failures locked one, and each further attempt restarted the lock (`IDS_086` \"User account is locked."
tags: ["claude-method", "law", "IDS_086"]
x-idmc-id: "L-METHOD-070"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Lockout avoidance across a fleet: one designated session, one attempt, one shared cache

Failed IDMC logins from every session and tool count against the same account; about six failures locked one, and each further attempt restarted the lock (`IDS_086` "User account is locked. Contact your organization administrator."). Stop all automated logins at the first rejection, let the owner reset (a reset also unlocks), confirm the password in a browser, then let ONE designated session make ONE attempt and share its cached session with every script and browser run. Login volume alone once tripped a lock (every probe opened fresh sessions), and cron pollers holding a stale password re-lock an account right after each unlock. Prefer a dedicated native automation user over a personal or SSO account; the Secure Agent keeps running scheduled work during a user lock.

# Evidence

A lock after 6 failures from 3 sessions; one successful login after the reset; no lockout across dozens of sessions with a shared cache[^evidence]

[^evidence]: Field evidence
