---
type: "IDMC Lesson"
title: "Renaming a catalog source is headless, but name-based filters on other sources must be renamed with it"
description: "GET the source, change `name`, PUT it back as multipart (`dataSource` part) to `ccgf-catalog-source-management/api/v1/datasources/<id>`: 200, the id is unchanged and the read-back shows the new name."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-141"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Renaming a catalog source is headless, but name-based filters on other sources must be renamed with it

GET the source, change `name`, PUT it back as multipart (`dataSource` part) to `ccgf-catalog-source-management/api/v1/datasources/<id>`: 200, the id is unchanged and the read-back shows the new name. An IICS source's Lineage Discovery filter of type 'Catalog Source Name' stores the other sources by NAME, so update that filter in the same change or lineage stitching silently loses them. Also update local name-to-id maps and scripts that key by name.

# Evidence

3 renames PUT 200 with read-back; the lineage filter values rewritten and read back (2026-09-30)[^evidence]

[^evidence]: Field evidence
