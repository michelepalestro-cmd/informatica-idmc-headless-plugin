---
type: "IDMC Lesson"
title: "After an org move, give every source-org object a delete verdict from the id map and the import log before deleting anything"
description: "Build the source-org decommission list from three inputs (the source inventory, the source-to-target id map and the target import's object log) and give each object one verdict: READY (the import created a twin and its…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-073"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After an org move, give every source-org object a delete verdict from the id map and the import log before deleting anything

Build the source-org decommission list from three inputs (the source inventory, the source-to-target id map and the target import's object log) and give each object one verdict: READY (the import created a twin and its target id is mapped); HOLD-VERIFY (the id map has a twin but the import log says 'Reuse existing object', so the target kept an older same-named object: compare content first); NO-TWIN (not in the target, for example an object the target rejected, such as initial-load tasks failing vendor validation with 403: never delete); test probes (delete any time); dependencies matched by name with no target id (connections, runtime environments, folders: delete last); and shared or vendor content (bundles, other teams' folders, hosted runtimes: never delete). Generate the list with a script so it can be rebuilt whenever the id map changes, and keep deletion a separate, owner-approved step after cutover and smoke tests ([L-CLEAN-034](../org-cleanup/L-CLEAN-034.md)).

# Evidence

228 source objects classified: 180 READY, 9 HOLD-VERIFY, 7 NO-TWIN (5 rejected initial-load tasks), 3 probes, 13 name-matched dependencies, 16 shared or vendor objects; built read-only from local files[^evidence]

[^evidence]: Field evidence
