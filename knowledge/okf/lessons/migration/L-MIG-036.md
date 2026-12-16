---
type: "IDMC Lesson"
title: "Build the source-to-target id map right after the import"
description: "For every migrated object record type, path, source v3 id, target v3 id (read from the target's objects list in the destination folder), source v2 id (the package's `repoInfo.repoHandle`) and target v2 id (found by name…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-036"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build the source-to-target id map right after the import

For every migrated object record type, path, source v3 id, target v3 id (read from the target's objects list in the destination folder), source v2 id (the package's `repoInfo.repoHandle`) and target v2 id (found by name only among the objects this import created, for example by create time and folder, because the same names can exist elsewhere). Add the dependencies matched by name (connections, runtime environments, folders). Every caller flip, checklist and cleanup reads this one file.

# Evidence

a flip tool remapped 138 name/id pairs with 0 mismatches against the map (2026-09-28)[^evidence]

[^evidence]: Field evidence
