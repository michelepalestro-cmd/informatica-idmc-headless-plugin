---
type: "IDMC Lesson"
title: "Sort a shared org into one tag per workload plus a top-level Archive project, without deleting anything"
description: "Give every Explore object exactly one owner tag (one per workload plus `archive`) and move what belongs to no workload into a new top-level `Archive` project, one folder per theme, with FRS `MoveEntities`."
tags: ["org-cleanup", "recipe", "FRS_108"]
x-idmc-id: "L-CLEAN-035"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sort a shared org into one tag per workload plus a top-level Archive project, without deleting anything

Give every Explore object exactly one owner tag (one per workload plus `archive`) and move what belongs to no workload into a new top-level `Archive` project, one folder per theme, with FRS `MoveEntities`. Ids, v2 task ids, schedules and run history survive the move. Make Archive a top-level project, never a folder inside a workload project, so the IICS catalog-source include filter on that project does not scan it. Refute each archive verdict before moving: FRS inbound refs, linear-taskflow membership, task-level schedules, recent runs (taskflow sub-entries included), and a grep of the orchestrator's code AND its JSON plan files for the v2 ids and names. Tag in place what cannot move: profiles (FRS_108), installed MDM app content, CAI assets stuck in the runtime. Bundle content cannot be tagged either. Keep the folders that generators write to, re-run a tag sweep after builds, and write a per-object undo log (id, from container, to container).

# Evidence

260 moves FRS_200 with every v2 task id read back unchanged; the orchestrator's id-based flows kept working; 725 objects tagged; nothing deleted[^evidence]

[^evidence]: Field evidence
