---
type: "IDMC Lesson"
title: "A locked user account does not stop the Secure Agent"
description: "The agent authenticates with its own agent token, so already-scheduled tasks keep running while the interactive user is locked out."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-014"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-19"}]
stale_after: "2026-12-17"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A locked user account does not stop the Secure Agent

The agent authenticates with its own agent token, so already-scheduled tasks keep running while the interactive user is locked out. REST job triggers, exports and UI work stop until the login works again. Keep login-independent work going and do not retry logins in a loop.

# Evidence

Schedules kept running during a lockout (2026-08-19)[^evidence]

[^evidence]: Field evidence
