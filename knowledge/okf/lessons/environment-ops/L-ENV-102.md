---
type: "IDMC Lesson"
title: "A force-expired OS password blocks every non-interactive key login: 'Password change required but no TTY available'"
description: "When a provider's password reset (console or API) force-expires root's password, sshd with `UsePAM yes` still accepts the public key but PAM's account phase returns NEW_AUTHTOK_REQD, so every `ssh host 'cmd'`, scp and a…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-102"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-01"}]
stale_after: "2026-11-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A force-expired OS password blocks every non-interactive key login: 'Password change required but no TTY available'

When a provider's password reset (console or API) force-expires root's password, sshd with `UsePAM yes` still accepts the public key but PAM's account phase returns NEW_AUTHTOK_REQD, so every `ssh host 'cmd'`, scp and automation run is refused ('You are required to change your password immediately ... no TTY available'); `ssh -tt` reaches a password-change prompt. Fixes that worked: drive the change once over a PTY (a pexpect script), then `chage -M -1 -m 0 -I -1 -E -1 root` and PASS_MAX_DAYS 99999; because a later provider reset force-expires again regardless of max-days, add a small systemd timer that clears a forced expiry at boot and every 15 minutes on a key-only host. The SFTP subsystem was not blocked by the interactive gate and gave file access meanwhile. This is a different failure from memory pressure (see the sshd OOM candidate): here authentication succeeds and the account phase refuses the session.

# Evidence

Repeated lockouts of the host running the warehouse and a Secure Agent; after the timer and chage fix, BatchMode key logins exit 0 across three reboots (2026-08-01)[^evidence]

[^evidence]: Field evidence
