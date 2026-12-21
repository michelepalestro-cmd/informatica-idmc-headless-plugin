---
type: "IDMC Lesson"
title: "Keep secrets out of the chat: server-side plan files, name assertions and recursive masking"
description: "Credential or auth changes are read from a plan file on the server (`{connections:[{connection_id, expect_name, updates, role}]}`), so secrets never pass through the transcript."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-163"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep secrets out of the chat: server-side plan files, name assertions and recursive masking

Credential or auth changes are read from a plan file on the server (`{connections:[{connection_id, expect_name, updates, role}]}`), so secrets never pass through the transcript. Each entry applies only if the live connection name equals `expect_name`. Placeholder entries (FILL_ME) are skipped. Every value whose key contains password, pwd, secret, token or passphrase is masked recursively in tool output ('***set***'). The opposite anti-pattern, seen in another server: a login tool that takes the password as a tool argument.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
