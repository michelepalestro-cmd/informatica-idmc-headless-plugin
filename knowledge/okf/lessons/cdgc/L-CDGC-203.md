---
type: "IDMC Lesson"
title: "A PostgreSQL catalog filter of type 'Tables' leaves views out, so mappings reading views show grey referenced nodes"
description: "With Metadata Filter Config Filter Type 'Tables' and a value such as `<schema>.*`, a PostgreSQL scan catalogs only tables: a schema that holds only views gets no assets at all, and every mapping that reads those views s…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-203"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A PostgreSQL catalog filter of type 'Tables' leaves views out, so mappings reading views show grey referenced nodes

With Metadata Filter Config Filter Type 'Tables' and a value such as `<schema>.*`, a PostgreSQL scan catalogs only tables: a schema that holds only views gets no assets at all, and every mapping that reads those views shows them as grey 'referenced' DataSets in lineage, even after the connection reference is MERGEd onto the database. Use Filter Type 'All' for schemas that hold views, rescan the database source, then rescan the IICS source.

# Evidence

a schema of views had 0 cataloged objects with 'Tables'; after 'All' + rescans its 4 objects resolved in lineage (2026-10-17)[^evidence]

[^evidence]: Field evidence
