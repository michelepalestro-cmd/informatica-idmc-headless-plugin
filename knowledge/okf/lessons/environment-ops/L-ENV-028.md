---
type: "IDMC Lesson"
title: "Write bind-mounted files in place so the container sees the change"
description: "Replacing a file (write a temp file and rename it, or delete and recreate) gives it a new inode, and a container that bind-mounts that single file keeps the old inode and never sees the change."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-028"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Write bind-mounted files in place so the container sees the change

Replacing a file (write a temp file and rename it, or delete and recreate) gives it a new inode, and a container that bind-mounts that single file keeps the old inode and never sees the change. For bind-mounted configs and env files open the file `r+`, `seek(0)`, write, `truncate()` (or pipe through `sudo tee` when permissions require). If a mounted directory is replaced on the host, the container keeps serving the old one until it is restarted.

# Evidence

A reverse-proxy config change that never took effect; every later flip used in-place writes[^evidence]

[^evidence]: Field evidence
