---
type: "IDMC Lesson"
title: "Secrets in automation: 0600 files read at run time, never on a command line"
description: "Keep each secret in a mode-0600 file on the host that uses it and read it at apply time inside the script that needs it; never pass it on a command line, echo it, or write it into boards or chat."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-089"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Secrets in automation: 0600 files read at run time, never on a command line

Keep each secret in a mode-0600 file on the host that uses it and read it at apply time inside the script that needs it; never pass it on a command line, echo it, or write it into boards or chat. When a secret is shown only once (an OAuth client secret), write it straight to its file with `os.open(path, O_CREAT|O_TRUNC|O_WRONLY, 0o600)`; if any part of it reaches a log, delete the client and recreate it. Mask the password in any echoed error (`.replace(pw, '***')`). Keep other OS users (for example a second agent's user) out of the apps' secret files, and report secret files by name only.

# Evidence

No secret values appeared in any receipt; the second agent's user was verified denied[^evidence]

[^evidence]: Field evidence
