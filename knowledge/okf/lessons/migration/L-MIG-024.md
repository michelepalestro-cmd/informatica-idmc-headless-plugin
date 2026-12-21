---
type: "IDMC Lesson"
title: "An import creates design objects only: deploy, publish and bind separately"
description: "The commit creates design objects (state SUCCESSFUL, `objects:null`): DBMI tasks are not deployed, CAI assets are not published, no schedule is bound, connections have no passwords, and objects may point at runtime envi…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-024"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An import creates design objects only: deploy, publish and bind separately

The commit creates design objects (state SUCCESSFUL, `objects:null`): DBMI tasks are not deployed, CAI assets are not published, no schedule is bound, connections have no passwords, and objects may point at runtime environments with no agent. Follow each import with the service's own step: DBMI `task/deploy`, CAI `asset/v1/publish`, a v2 schedule bind. MDM model deploy is still a UI step in these sources (disputed). Check that objects already in the org survive each commit. Supersedes [L-MIG-067](../migration/L-MIG-067.md).

# Evidence

each follow-up step was needed before anything ran (2026-09-22 to 2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MIG-067](../migration/L-MIG-067.md)
