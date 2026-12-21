---
type: "IDMC Lesson"
title: "Keep a shared org tidy: builders place assets at creation and an hourly guard sweeps"
description: "Make every builder place new assets into the owned project and folder at creation (FRS `MoveEntities`) and tag them (`POST /public/core/v3/TagObjects`, at most 50 per call), through one shared place-and-tag helper; run…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-086"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep a shared org tidy: builders place assets at creation and an hourly guard sweeps

Make every builder place new assets into the owned project and folder at creation (FRS `MoveEntities`) and tag them (`POST /public/core/v3/TagObjects`, at most 50 per call), through one shared place-and-tag helper; run an hourly guard that moves owned-name assets found outside the folder, tags untagged ones and warns on unclassifiable new assets. The guard relies on a strict name-prefix convention per service. Check that its v3 type filter is exact: `type=='DBMI'` returns 0 rather than an error, so assets of type `DBMI_TASK` sat outside the folder unnoticed.

# Evidence

0 strays after the audit; 23 misplaced ingestion tasks found once the type name was corrected[^evidence]

[^evidence]: Field evidence
