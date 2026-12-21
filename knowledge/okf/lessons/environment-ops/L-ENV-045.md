---
type: "IDMC Lesson"
title: "Scrub git history properly: tags, orphan commits, example files, inspect output"
description: "Secrets hide beyond `.env`: redact `docker inspect` `Config.Cmd`, `Args` and `Entrypoint` as well as `Env` (command-line passwords survive env-only redaction); scan `.example` files and backups (`*.bak`, `config.json.ba…"
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-045"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scrub git history properly: tags, orphan commits, example files, inspect output

Secrets hide beyond `.env`: redact `docker inspect` `Config.Cmd`, `Args` and `Entrypoint` as well as `Env` (command-line passwords survive env-only redaction); scan `.example` files and backups (`*.bak`, `config.json.bak-*`), because generated examples can retain real values; scan every file type. Git tags and any other ref pin pre-scrub commits: after scrubbing a branch, delete or recreate every tag on the old commits and verify that no branch or tag on any remote still reaches the old secret SHAs; rebuilding scrubbed branches as orphan commits makes old blobs unreachable. Scan with a battery (a secrets scanner in no-git mode, literal regexes, a high-entropy quoted-assignment rule), know its false positives, and add an independent critic scan.

# Evidence

An independent clean-room scan caught two secrets that the capture's own gate had missed[^evidence]

[^evidence]: Field evidence
