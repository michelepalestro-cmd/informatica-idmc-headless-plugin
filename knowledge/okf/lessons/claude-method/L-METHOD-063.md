---
type: "IDMC Lesson"
title: "A CLAIM names the items owned and the actions peers must not take; fence live files"
description: "When taking a lane, post a CLAIM with timestamp and session identity that lists the items now owned and the actions peers must not take (for example: do not create or run these tasks, do not restart the Secure Agent, do…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-063"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CLAIM names the items owned and the actions peers must not take; fence live files

When taking a lane, post a CLAIM with timestamp and session identity that lists the items now owned and the actions peers must not take (for example: do not create or run these tasks, do not restart the Secure Agent, do not stop the legacy service), and post "CLAIM RELEASED - free for any session" when done. Runbooks carry an explicit FENCE listing paths and services another session owns; if another session appears to be editing live files (recent modification times), stay off them, switch to verification or read-only work, and log that you did.

# Evidence

Claim and release comments; fenced files were not touched by peers[^evidence]

[^evidence]: Field evidence
