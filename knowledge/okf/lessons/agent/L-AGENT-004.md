---
type: "IDMC Lesson"
title: "Installer disk and log traps"
description: "The Linux installer is about 382 MB and needs about 2 GB to unpack."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-004"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Installer disk and log traps

The Linux installer is about 382 MB and needs about 2 GB to unpack. A full disk produces blank logs and stuck runs that look like application bugs. nohup logs can come back empty because of buffering; do not read that as silence.

# Evidence

Observed during an install (2026-07-26)[^evidence]

[^evidence]: Field evidence
