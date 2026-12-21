---
type: "IDMC Lesson"
title: "The CDC role needs replication and read, not DML on the application tables"
description: "A Database Ingestion CDC source role needs REPLICATION, CONNECT and SELECT on the captured tables, plus CREATE on the one schema where DBMI writes its persistence table."
tags: ["dbmi-cdc", "security"]
x-idmc-id: "L-DBMI-013"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CDC role needs replication and read, not DML on the application tables

A Database Ingestion CDC source role needs REPLICATION, CONNECT and SELECT on the captured tables, plus CREATE on the one schema where DBMI writes its persistence table. A governance review found a CDC role holding full DML on 27 application tables; scope it down.

# Evidence

access-map finding (2026-09-28)[^evidence]

[^evidence]: Field evidence
