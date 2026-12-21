---
type: "IDMC Lesson"
title: "A user lockout does not stop the Secure Agent, only work that needs a user session"
description: "The Secure Agent authenticates with its own agent token, so already-scheduled tasks keep running while the interactive user is locked; REST job triggers, exports and UI work are blocked."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-044"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-19"}]
stale_after: "2026-12-17"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A user lockout does not stop the Secure Agent, only work that needs a user session

The Secure Agent authenticates with its own agent token, so already-scheduled tasks keep running while the interactive user is locked; REST job triggers, exports and UI work are blocked. Keep login-independent work going during a lock.

# Evidence

Schedules kept running during a lock (2026-08-19)[^evidence]

[^evidence]: Field evidence
