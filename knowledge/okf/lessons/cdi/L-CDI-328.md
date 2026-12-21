---
type: "IDMC Lesson"
title: "v2 detail by federated id works only for mapping tasks: mttask/frs/<id>; dsstask/<frsId> and workflow/<frsId> give 500"
description: "`GET <serverUrl>/api/v2/mttask/frs/<v3 object id>` returns the mapping task (documented; the bare `mttask/<frsId>` also answered but is not guaranteed)."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-328"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 detail by federated id works only for mapping tasks: mttask/frs/<id>; dsstask/<frsId> and workflow/<frsId> give 500

`GET <serverUrl>/api/v2/mttask/frs/<v3 object id>` returns the mapping task (documented; the bare `mttask/<frsId>` also answered but is not guaranteed). The same trick fails for other types: `GET /api/v2/dsstask/<frsId>` and `/api/v2/workflow/<frsId>` answer 500. Synchronization tasks and linear taskflows must be read by name (`dsstask/name/<name>`, `workflow/name/<name>`), and those lookups are org-wide, not folder-scoped, so two same-named tasks in different folders cannot be told apart through them; warn on duplicates found in v3 objects. A DSS detail carries sourceConnectionId, targetConnectionId and sourceObjects[] but no runtime environment (srcRuntimeAttrs/tgtRuntimeAttrs come back empty).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
