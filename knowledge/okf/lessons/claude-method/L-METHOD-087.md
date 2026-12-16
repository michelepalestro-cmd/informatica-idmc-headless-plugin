---
type: "IDMC Lesson"
title: "Keep secrets out of transcripts: use them where they live and print only key names"
description: "Never print credential files: use them on the host or inside the container that holds them (for example psql with the password taken from the container's own environment, or a script that reads the env file itself)."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-087"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep secrets out of transcripts: use them where they live and print only key names

Never print credential files: use them on the host or inside the container that holds them (for example psql with the password taken from the container's own environment, or a script that reads the env file itself). Print only key names. Inspect credential files of unknown format only with size and metadata commands (`wc -c`, `stat`), never `cat`, `head` or `grep`, because name=value redaction filters miss files that are plain lines (user on one line, password on the next). `docker inspect` prints DSN passwords from the environment. Treat anything printed into a transcript, and any session cookie pasted into one, as exposed and due for rotation.

# Evidence

Credential files printed into session transcripts on three different days; each was logged for rotation[^evidence]

[^evidence]: Field evidence
