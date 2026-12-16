---
type: "IDMC Lesson"
title: "Rename a repository object in place: PATCH the FRS Documents entity, not BaseEntities"
description: "`PATCH https://<pod>.<domain>.informaticacloud.com/frs/api/v1/Documents('<frsId>')` with header `IDS-SESSION-ID` and body `{\"name\": \"<new name>\"}` answers 204 and renames the object in place: the id is unchanged, and `G…"
tags: ["migration", "route", "400", "403", "FRS_068"]
x-idmc-id: "L-MIG-075"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rename a repository object in place: PATCH the FRS Documents entity, not BaseEntities

`PATCH https://<pod>.<domain>.informaticacloud.com/frs/api/v1/Documents('<frsId>')` with header `IDS-SESSION-ID` and body `{"name": "<new name>"}` answers 204 and renames the object in place: the id is unchanged, and `GET /public/core/v3/objects` (path), `GET /api/v2/mapping/<id>` and `GET /api/v2/mttask/<id>` show the new name at once. Proven on mappings (DTEMPLATE), mapping tasks (MTT) and CLAIRE structure models (SAAS_STRUCTURE_DISCOVERY); names with spaces, a dot and a hyphen were accepted. A task keeps its mapping and a Structure Parser keeps its model, because both bind by id; a task run after the rename loaded the same rows as before. The same PATCH on `BaseEntities('<id>')` gives `400 FRS_068` 'Operation not allowed for the entity set BaseEntities': the opposite of a delete, where `BaseEntities` works and `Documents` gives 403 ([L-CLEAN-005](../org-cleanup/L-CLEAN-005.md)). FRS has no Rename action in its `$metadata`. Probe on a scratch object first and keep `{id, old name}` as the undo. Exporting, renaming and re-importing a package instead creates a second object, because the import matches by path.

# Evidence

Scratch mapping renamed and renamed back (204/204, v2 by-name read 200); 2 mappings, 2 tasks and 1 structure model renamed twice with read-back; task run after the rename 12 read / 9 loaded, the same as before; BaseEntities PATCH 400 FRS_068[^evidence]

[^evidence]: Field evidence
