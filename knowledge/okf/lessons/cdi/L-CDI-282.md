---
type: "IDMC Lesson"
title: "An Update through a target object that declares only some of the table's columns leaves the other columns untouched"
description: "Proven on BigQuery V2."
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-282"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An Update through a target object that declares only some of the table's columns leaves the other columns untouched

Proven on BigQuery V2. A mapping wrote an Update, keyed on the primary-key column, through a target object that declared only 3 of the table's columns, and the other columns kept their values. Use this to write a few derived fields (an id, a flag) back into a wide table without carrying every column through the mapping. Declare the key as the update key. The task keeps its own copy of the target object ([L-CDI-271](../cdi/L-CDI-271.md)), so check the task again after you change the target definition. Upsert semantics differ by connector ([L-CDI-207](../cdi/L-CDI-207.md)), so test on the target you use.

# Evidence

a 3-column Update target written into a wide table: the other columns kept their values after the run (2026-10-28)[^evidence]

[^evidence]: Field evidence
