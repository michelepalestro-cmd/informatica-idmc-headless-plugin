---
type: "IDMC Lesson"
title: "CAI publish has no REST verb; a human must click Publish in Application Integration"
description: "Believed because `POST .../objects/<id>/publish`, `/publish` and `/appint/v1/process/publish` returned 404 and the legacy `active-bpel/asset/publish` returned 403; a bootstrap reference kept listing publish as UI-only u…"
tags: ["cai", "wall", "404"]
x-idmc-id: "L-CAI-097"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-001.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI publish has no REST verb; a human must click Publish in Application Integration

Believed because `POST .../objects/<id>/publish`, `/publish` and `/appint/v1/process/publish` returned 404 and the legacy `active-bpel/asset/publish` returned 403; a bootstrap reference kept listing publish as UI-only until late July. The probes used the wrong path and the pod host instead of `<pod>-cai`. Was believed 2026-07-04 to 2026-07-26; overturned by [L-CAI-001](../cai/L-CAI-001.md).

# Evidence

404/403 probes (2026-07-04 to 2026-07-08)[^evidence]

[^evidence]: Field evidence
