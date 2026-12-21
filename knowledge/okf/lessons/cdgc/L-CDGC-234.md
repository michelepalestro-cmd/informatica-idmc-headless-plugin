---
type: "IDMC Lesson"
title: "The generic JDBC catalog-source type offers no Lineage Discovery capability: lineage for a database reached only through JDBC comes from the IICS source or curated edges"
description: "`GET https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/type/JDBC/capability/<Capability>/configuration` (L-CDGC-016) answered 200 for Metadata Extraction, Data Profiling, Data Quality,…"
tags: ["cdgc", "fact", "400", "404"]
x-idmc-id: "L-CDGC-234"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The generic JDBC catalog-source type offers no Lineage Discovery capability: lineage for a database reached only through JDBC comes from the IICS source or curated edges

`GET https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/type/JDBC/capability/<Capability>/configuration` ([L-CDGC-016](../cdgc/L-CDGC-016.md)) answered 200 for Metadata Extraction, Data Profiling, Data Quality, Data Classification, Relationship Discovery and Glossary Association, but 404 'capability configuration does not exist' for Lineage Discovery; an invented capability name answers 400 'invalid type or capability', so the 404 means 'not offered'. A database cataloged through a JDBC source therefore gets no view-SQL lineage (native scanners derive it, [L-CDGC-087](../cdgc/L-CDGC-087.md)). For such a database, get IDMC lineage from an IICS catalog source scoped to the project plus a connection-assignment MERGE onto the JDBC source ([L-CDGC-086](../cdgc/L-CDGC-086.md), [L-CDGC-159](../cdgc/L-CDGC-159.md)), and publish curated table and column edges for logic that runs inside the database ([L-CDGC-179](../cdgc/L-CDGC-179.md)). Read the type's capability configurations before promising lineage for any source type.

# Evidence

Capability configuration reads for the JDBC type: 6 x 200, Lineage Discovery 404, a bogus capability 400 (2026-11-01)[^evidence]

[^evidence]: Field evidence
