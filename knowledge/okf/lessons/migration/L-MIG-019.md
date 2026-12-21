---
type: "IDMC Lesson"
title: "Edit a package: the inner file, its objectRefs, and upper-case SHA-256 lines for changed files only"
description: "(1) Change the inner file (rewrite the nested zip where there is one)."
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-019"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Edit a package: the inner file, its objectRefs, and upper-case SHA-256 lines for changed files only

(1) Change the inner file (rewrite the nested zip where there is one). (2) In `exportMetadata.v2.json` adjust or remove the object's entry and remap every `objectRefs` list that points at a changed or removed guid; each objectRef must point at an object present in the package. (3) In `exportPackage.chksum` replace only the lines of the files you changed with `<path>=<SHA-256 hex, upper case>`, including the line for `exportMetadata.v2.json` itself, and keep every other line byte-identical (the opaque object-hash lines stay valid). A missed hash gives `MigrationSvc_073 'package has been modified'`; a dangling objectRef gives `MigrationSvc_031` with empty details.

# Evidence

checksumValid true and SUCCESSFUL imports after each edit (2026-09-22 to 2026-09-29)[^evidence]

[^evidence]: Field evidence
