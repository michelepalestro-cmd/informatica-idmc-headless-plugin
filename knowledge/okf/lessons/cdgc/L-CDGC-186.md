---
type: "IDMC Lesson"
title: "Catalog-source names may contain spaces, dots and hyphens; rewrite the lineage filters that name them in the same pass"
description: "A catalog-source rename by multipart PUT (L-CDGC-141) accepted display-style names such as '<Demo> 3.0 - Snowflake', not only snake_case: 200, id unchanged, read-back shows the name."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-186"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog-source names may contain spaces, dots and hyphens; rewrite the lineage filters that name them in the same pass

A catalog-source rename by multipart PUT ([L-CDGC-141](../cdgc/L-CDGC-141.md)) accepted display-style names such as '<Demo> 3.0 - Snowflake', not only snake_case: 200, id unchanged, read-back shows the name. Rename the sources a data-integration source's Lineage Discovery filter lists ('Catalog Source Name') first, then rewrite that filter's values in the same PUT as the data-integration source's own rename, so stitching never points at a name that no longer exists. Also check that source's Metadata Extraction filter: it names projects by their name, so a project renamed in Explore silently drops out of the next scan.

# Evidence

4 catalog sources renamed with spaces and a dot (PUT 200 x4, read-back); the lineage filter rewritten and read back[^evidence]

[^evidence]: Field evidence
