---
type: "IDMC Lesson"
title: "Put systems the catalog cannot scan (Kafka topics, JMS queues, CAI processes, BI workbooks) into lineage as real artifacts in a File System catalog source, joined by curated edges"
description: "When the catalog has no scanner for a hop (here Kafka topics, JMS queues, CAI processes and BI workbooks), do not invent nodes."
tags: ["cdgc", "pattern"]
x-idmc-id: "L-CDGC-236"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Put systems the catalog cannot scan (Kafka topics, JMS queues, CAI processes, BI workbooks) into lineage as real artifacts in a File System catalog source, joined by curated edges

When the catalog has no scanner for a hop (here Kafka topics, JMS queues, CAI processes and BI workbooks), do not invent nodes. Drop genuine artifacts into a folder cataloged by a File System catalog source: one captured message per topic and queue, the exported XML definitions of the published CAI processes, and the exported workbook definitions. Then publish curated table-level edges ([L-CDGC-179](../cdgc/L-CDGC-179.md)) from those files to the ledger, warehouse and target tables the scanners did catalog. A walk over the lineage segments ([L-CDGC-181](../cdgc/L-CDGC-181.md)) then runs end to end from the queue files to the database targets and the workbooks. Label these nodes as stand-ins wherever you show them. Refines [L-CDGC-233](../cdgc/L-CDGC-233.md).

# Evidence

41 curated edges; graph walk 77 nodes, 120 edges; from the JMS queue files to all 5 database tables and all 3 workbooks; 6 business chains checked hop by hop (2026-10-08)[^evidence]

[^evidence]: Field evidence
