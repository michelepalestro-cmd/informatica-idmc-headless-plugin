---
type: "IDMC Lesson"
title: "Clean an org in five steps: prove it, agree a keep list, back up, delete in order, read back"
description: "(1) Prove the org."
tags: ["org-cleanup", "process"]
x-idmc-id: "L-CLEAN-002"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clean an org in five steps: prove it, agree a keep list, back up, delete in order, read back

(1) Prove the org. (2) Agree explicit KEEP and DELETE lists by id, and move into KEEP anything a KEEP object uses. (3) Back up everything on the DELETE list. (4) Delete in dependency order, matching by id (frsGuid), never by name. (5) Log each write with its read-back, tell the migration lead before each batch, and never delete while an import runs. Undo = re-import the backup package with REUSE, then republish CAI; agents and runtime environments must be re-registered.

# Evidence

one pass removed 81 of 83 CAI objects, 18 mapping tasks, 18 mappings, 25 DQ assets, 9 connections, agents, runtime environments, schedules and 29 users with 0 KEEP objects touched (2026-09-28)[^evidence]

[^evidence]: Field evidence
