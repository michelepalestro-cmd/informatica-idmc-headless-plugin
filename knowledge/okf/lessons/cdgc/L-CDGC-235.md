---
type: "IDMC Lesson"
title: "An Oracle catalog scan fails with ORA-00942 on SYS.DBA_* views until the scan user has SELECT_CATALOG_ROLE"
description: "The CDGC Oracle scanner reads the database's data-dictionary views (SYS.DBA_*), not only the schema's own tables."
tags: ["cdgc", "error"]
x-idmc-id: "L-CDGC-235"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An Oracle catalog scan fails with ORA-00942 on SYS.DBA_* views until the scan user has SELECT_CATALOG_ROLE

The CDGC Oracle scanner reads the database's data-dictionary views (SYS.DBA_*), not only the schema's own tables. With a schema user that owns the tables but has no dictionary access, the first Metadata Extraction failed with ORA-00942 (table or view does not exist) on SYS.DBA_* views. Grant the scan user read-only dictionary access (`GRANT SELECT_CATALOG_ROLE TO <user>`), then rescan; give it no write privileges. Make this grant part of the database user setup, before the catalog source is created.

# Evidence

first scan FAILED with ORA-00942 on SYS.DBA_*; after GRANT SELECT_CATALOG_ROLE the rescan COMPLETED: 1 PDB, 1 schema, 5 tables (2026-10-08)[^evidence]

[^evidence]: Field evidence
