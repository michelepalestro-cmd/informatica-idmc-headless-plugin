---
type: "IDMC Lesson"
title: "Deploys export the current version, apply, verify and roll back in the same run"
description: "A deploy script exports the current version first (the undo), applies the change, runs the verification calls and restores the export automatically if any check fails, all in one run, so a failed deploy never waits for…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-016"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Deploys export the current version, apply, verify and roll back in the same run

A deploy script exports the current version first (the undo), applies the change, runs the verification calls and restores the export automatically if any check fails, all in one run, so a failed deploy never waits for a human to notice. For IDMC design objects this is export, swap, import OVERWRITE, publish, verify or roll back.

# Evidence

Name-rule redeploys of CAI processes ran this way[^evidence]

[^evidence]: Field evidence
