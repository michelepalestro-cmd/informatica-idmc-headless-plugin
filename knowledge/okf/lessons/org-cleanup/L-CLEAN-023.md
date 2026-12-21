---
type: "IDMC Lesson"
title: "Delete superseded tasks only after a chunked export backup and a name-to-id map"
description: "Export the tasks with v3 export in chunks (for example 20 per package) and save a name to frsGuid map; the undo is a re-import of those packages."
tags: ["org-cleanup", "process"]
x-idmc-id: "L-CLEAN-023"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete superseded tasks only after a chunked export backup and a name-to-id map

Export the tasks with v3 export in chunks (for example 20 per package) and save a name to frsGuid map; the undo is a re-import of those packages. Keep live-plan tasks and templates, delete only superseded ones (shadow copies, spikes, failed probes), and leave cheap, harmless evidence in place.

# Evidence

50 tasks deleted with the live pipeline unaffected (2026-09-24)[^evidence]

[^evidence]: Field evidence
