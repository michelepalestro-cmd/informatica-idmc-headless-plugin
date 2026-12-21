---
type: "IDMC Lesson"
title: "After a migration, address objects by id: the target may hold same-named objects"
description: "A target org that already holds content can contain objects with the same names in other folders (15 task names collided in one migration)."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-037"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After a migration, address objects by id: the target may hold same-named objects

A target org that already holds content can contain objects with the same names in other folders (15 task names collided in one migration). Import into a dedicated project, never overwrite unrelated objects, check which legacy agents are still alive before installing a new one, and make every tool and caller use ids from the id map, never names.

# Evidence

name collisions found after the import (2026-09-28)[^evidence]

[^evidence]: Field evidence
