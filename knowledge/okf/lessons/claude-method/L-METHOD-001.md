---
type: "IDMC Lesson"
title: "Credentials come from environment variables or a 0600 file outside any repo, never literals"
description: "Read IDMC credentials at run time from environment variables (for example `IDMC_USER` / `IDMC_PASS`) or from a mode-0600 file that lives outside every repository and shared folder, one file per org."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-001"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Credentials come from environment variables or a 0600 file outside any repo, never literals

Read IDMC credentials at run time from environment variables (for example `IDMC_USER` / `IDMC_PASS`) or from a mode-0600 file that lives outside every repository and shared folder, one file per org. Never put a credential literal in a script, a committed config, a command line, a tracker comment or chat. Session caches, OAuth env files and service-account key files are credentials too: gitignore them and keep them 0600. A path to a secret is fine to share; its contents are not.

# Evidence

Standing rule of the reference skill and of the September host tooling; secret-scan gates on committed tooling came back clean[^evidence]

[^evidence]: Field evidence
