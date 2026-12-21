---
type: "IDMC Lesson"
title: "Write-capable tooling: dry run by default, --execute to act, backup plus UNDO log plus manifest"
description: "Scripts that change live systems run as a dry run unless `--execute` is given and print exactly what they would do."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-013"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Write-capable tooling: dry run by default, --execute to act, backup plus UNDO log plus manifest

Scripts that change live systems run as a dry run unless `--execute` is given and print exactly what they would do. With `--execute` they first back each file or object up into a timestamped directory (preserving mode, so 0600 stays 0600), append one line per change to an UNDO log (`restore <backup> -> <path>` or `delete <path> (created)`), write a manifest, and offer `rollback --backup <ts>`. Cron changes are made by commenting lines out with a tag, so the undo is mechanical. For IDMC objects the backup is a v3 export package (undo = re-import with REUSE).

# Evidence

The backup sets were used for a real flip-back and for several rollbacks[^evidence]

[^evidence]: Field evidence
