---
type: "IDMC Lesson"
title: "Steward and data-owner (stakeholder) assignment had no REST write"
description: "Asset stakeholder attributes (`core.assignedStakeholders`, `core.stakeholders`) are read-only over REST: stewardship, stakeholder and responsibility paths 404, `/data360/asset/v1/*/stakeholders` 404/405 (PUT 405) across…"
tags: ["cdgc", "wall", "405"]
x-idmc-id: "L-CDGC-066"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Steward and data-owner (stakeholder) assignment had no REST write

Asset stakeholder attributes (`core.assignedStakeholders`, `core.stakeholders`) are read-only over REST: stewardship, stakeholder and responsibility paths 404, `/data360/asset/v1/*/stakeholders` 404/405 (PUT 405) across 100+ variants, per-object PATCH 404, and there is no stakeholder object to clone. `PUT /dataCollections/<id>` with stakeholder ids echoes 200 but does not persist. Assign in MCC > Associations > Stakeholders > Assign Stakeholders (roles must exist in Administrator) and keep ownership as code (a RACI table) as the authoritative store. Not re-probed with the September 2026 content-API segments.

# Evidence

404/405 across 100+ variants; echo-only 200 disproved by re-GET[^evidence]

[^evidence]: Field evidence
