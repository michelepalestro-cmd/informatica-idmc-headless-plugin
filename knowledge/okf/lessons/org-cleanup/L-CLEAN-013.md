---
type: "IDMC Lesson"
title: "Delete in dependency order"
description: "CAI unpublish (processes, then app connections, then connectors), CAI assets, taskflows (after unbinding their schedules), mapping tasks, mappings, DBMI tasks (stop, undeploy, then FRS delete), DQ assets and profiles, c…"
tags: ["org-cleanup", "process"]
x-idmc-id: "L-CLEAN-013"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete in dependency order

CAI unpublish (processes, then app connections, then connectors), CAI assets, taskflows (after unbinding their schedules), mapping tasks, mappings, DBMI tasks (stop, undeploy, then FRS delete), DQ assets and profiles, connections (after a used-by check), agents, runtime environments, schedules, empty folders, empty projects, users. For CDGC, delete glossary items and purge the catalog sources over REST, then delete the source definitions in the UI.

# Evidence

the order held across a full org cleanup and a one-app removal in two orgs (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
