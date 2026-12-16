---
type: "IDMC Lesson"
title: "License-installed MDM bundle content cannot be deleted headless, even by an admin: FRS answers 403 FRS_127"
description: "In an org provisioned with MDM bundles, the bundle projects' content (for example the unused C360/P360/S360 objects) unpublished fine, but `DELETE` of the entities through FRS BaseEntities answered 403 FRS_127 \"permissi…"
tags: ["migration", "wall", "403", "FRS_127"]
x-idmc-id: "L-MIG-084"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# License-installed MDM bundle content cannot be deleted headless, even by an admin: FRS answers 403 FRS_127

In an org provisioned with MDM bundles, the bundle projects' content (for example the unused C360/P360/S360 objects) unpublished fine, but `DELETE` of the entities through FRS BaseEntities answered 403 FRS_127 "permission [delete] not available" for an org admin. The content is system-locked like the Add-On Bundles ([L-CLEAN-016](../org-cleanup/L-CLEAN-016.md)). Republish what was unpublished (state restored and verified) and leave bundle content in place; hide it from demo users with roles instead. Refines [L-CLEAN-016](../org-cleanup/L-CLEAN-016.md).

# Evidence

Unpublish OK, delete 403 FRS_127, republish restored all 7 objects (2026-10-16)[^evidence]

[^evidence]: Field evidence
