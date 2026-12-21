---
type: "IDMC Lesson"
title: "Put every IDMC call behind one org-aware session module"
description: "Give every script on a host one small module that exposes `sess()`, `get()`, `post()`, `call(method, path, body, v3=False)` and `v3_login()`, plus the constants `ORG` and `HOST`."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-002"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Put every IDMC call behind one org-aware session module

Give every script on a host one small module that exposes `sess()`, `get()`, `post()`, `call(method, path, body, v3=False)` and `v3_login()`, plus the constants `ORG` and `HOST`. The org comes from an env var (for example `IDMC_ORG`), else the first word of a switch file, else a safe default; each org has its own creds file, session cache and login host. Moving a whole host to another org is then one write to the switch file plus remapped id files; a single cron job can stay pinned to the old org by setting the env var on its line, and scripts that must only ever touch one org assert `ORG` at import time.

# Evidence

A host was flipped between orgs with one switch-file write; post-flip verification returned the new org id and pod base[^evidence]

[^evidence]: Field evidence
