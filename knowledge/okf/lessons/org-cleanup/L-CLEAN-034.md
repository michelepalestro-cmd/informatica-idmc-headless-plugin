---
type: "IDMC Lesson"
title: "Delete retired mapping tasks in gated waves: categorise, scan configuration files too, merge every keep list, export, DELETE, read back, rescan the catalog"
description: "Inventory every mapping task fresh and put each in exactly one category: LIVE (in a lane, linear taskflow, taskflow or schedule), REFERENCED IN CODE OR CONFIGURATION, RAN SINCE <time>, BLOCKED BY A DORMANT TASKFLOW, SCR…"
tags: ["org-cleanup", "process", "403"]
x-idmc-id: "L-CLEAN-034"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete retired mapping tasks in gated waves: categorise, scan configuration files too, merge every keep list, export, DELETE, read back, rescan the catalog

Inventory every mapping task fresh and put each in exactly one category: LIVE (in a lane, linear taskflow, taskflow or schedule), REFERENCED IN CODE OR CONFIGURATION, RAN SINCE <time>, BLOCKED BY A DORMANT TASKFLOW, SCRATCH, or SAFE. The reference scan must cover every file type the orchestrators and hosts read (.json, .yaml, .env, cron entries), not only code: a scan of .py and .sh files missed 11 tasks named in an orchestrator's rollback-plan JSON, so 25 'SAFE' candidates were really 13; treat bookkeeping fields such as 'replaces', 'replaced' or 'excluded' lists as non-uses. Objects that belong to another workload sharing the org look SAFE because nothing in your stack calls them: merge the keep lists of every application in the org (one such task was pulled at the last minute). Keep rollback-path objects until the agreed soak date (for example one green week) and delete them in a later wave. Right before each delete re-verify every object: the name still matches the id; no task-level schedule (the v2 list hides `scheduleId`, so GET each task, [L-CDI-146](../cdi/L-CDI-146.md)); not in any lane or taskflow (taskflow references page at 50); no run since the cutoff, including taskflow sub-entries. Download and open a v3 export package of exactly these objects, then `DELETE /api/v2/mttask/<id>` (200) and read back (403 = gone); delete a now-empty schedule only after confirming that no task or taskflow references it. Afterwards rescan the IICS catalog source so lineage drops the deleted objects (Metadata Change Option = Delete, [L-CDGC-028](../cdgc/L-CDGC-028.md)). Undo is a v3 import of the package (new ids, so nothing may call them by id). Delete your own scratch drafts with the same backup step ([L-CLEAN-024](../org-cleanup/L-CLEAN-024.md), [L-CLEAN-025](../org-cleanup/L-CLEAN-025.md)).

# Evidence

Wave 1: a re-inventory cut 25 candidates to 13; 13 tasks and 1 empty schedule deleted, each DELETE 200 and read-back 403, after a 20-entry export package was checked; no lane impact and no overlap with the live plan[^evidence]

[^evidence]: Field evidence
