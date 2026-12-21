---
type: "IDMC Lesson"
title: "Initial-load (UNLOAD) tasks fail import validation with 403 FORBIDDEN when the target agent has no DBMI engine"
description: "Importing UNLOAD tasks failed with 'Cannot validate vendor for task with type UNLOAD because of the following error: Response: 403 FORBIDDEN."
tags: ["dbmi-cdc", "error", "403"]
x-idmc-id: "L-DBMI-032"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Initial-load (UNLOAD) tasks fail import validation with 403 FORBIDDEN when the target agent has no DBMI engine

Importing UNLOAD tasks failed with 'Cannot validate vendor for task with type UNLOAD because of the following error: Response: 403 FORBIDDEN. Access denied.', and because an import is all-or-nothing the other 180 objects in the package were skipped. The likely cause was that the target agent had no Database Ingestion engine yet (not proven). Enable the engine first, or drop these tasks from the package and create them with task/create later.

# Evidence

5 vendor-validation errors plus 180 'skipped because of previous failures' (2026-09-28)[^evidence]

[^evidence]: Field evidence
