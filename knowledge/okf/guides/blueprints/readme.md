---
type: "IDMC Blueprint"
title: "Demo blueprints"
description: "Optional, rebuildable examples of whole IDMC builds. Each has a README.md (what and why) and a numbered BUILD.md; every write is a dry run until --execute --expect-org <orgIdV3>. Conventions: BLUEPRINT_CONVENTIONS.md."
tags: ["blueprint"]
x-idmc-id: "G:blueprints/readme"
x-idmc-source: "toolkit/demos/README.md"
generated: {"by": "idmc-mp/kb"}
sources: [{"id": "source", "resource": "toolkit/demos/README.md", "title": "Source document (edit this, then rebuild)"}]
---

# Demo blueprints

Optional, rebuildable examples of whole IDMC builds. Each has a `README.md` (what and why) and a numbered `BUILD.md`;
every write is a dry run until `--execute --expect-org <orgIdV3>`. Conventions: [BLUEPRINT_CONVENTIONS.md](../../../../toolkit/demos/BLUEPRINT_CONVENTIONS.md).

| Blueprint | What it shows | IDMC services | Rebuild |
|---|---|---|---|
| [`customer_master_csv`](../../../../toolkit/demos/customer_master_csv/README.md) | A messy customer CSV cleaned, de-duplicated and given stable customer ids, written back as CSV files; proven offline in under a second by `check.py`, with a timed live run | CDI on a Secure Agent (flat files), native transformations only | 20-40 min first time |
| [`retail_data_foundation`](../../../../toolkit/demos/retail_data_foundation/README.md) (`rdf_`) | A multi-store retailer's whole data layer: Postgres -> CDC -> BigQuery, consolidated mappings to a golden customer record, DQ scorecard, reverse ETL to Postgres and Salesforce (batch and real time), catalog with glossary, classification and lineage | CDC (Database Ingestion), CDI, CAI, CDQ / Profiling, CDGC, address verification | 2-3 h first time |
| [`bid_desk_document_parsing`](../../../../toolkit/demos/bid_desk_document_parsing/README.md) (`bid_`) | Bid documents attached in the CRM -> SharePoint -> CLAIRE document parsing -> DQ rules -> a bid-readiness decision -> Snowflake -> one Tableau workbook (6 tabs); Run / What-if / Reset loop | CDI, CLAIRE parsing (Structure Parser), CDQ, CDGC, taskflows | about half a day |
| [`message_bus_kafka_cai`](../../../../toolkit/demos/message_bus_kafka_cai/README.md) (`mbr_`) | A legacy JMS retail integration bus replaced by Kafka + CAI: subscribers, validate / transform / route, retry with backoff, error queue, dead-letter and replay, JMS-to-Kafka bridge, nightly CDI batch to Oracle | CAI (Kafka / AMQP listeners, processes), CDI | 2-3 h |
| [`salesforce_dirty_to_golden`](../../../../toolkit/demos/salesforce_dirty_to_golden/README.md) (`sfg_`) | A messy Salesforce CRM made clean in place: companies matched to one golden account, contacts and deals re-linked, every contact scored by CDQ rules and merged into a golden person, deal totals rolled up per company; catalog lineage and glossary on top; a 30-step build that marks each step MCP, REST or Salesforce API | CDI, CDQ, CDGC, managed MCP servers (Salesforce -> Secure Agent -> Salesforce) | about 2 h |

The blueprints name concrete systems only so that they can be rebuilt end to end as written. They are not a
recommended stack: to build the same pattern on your own systems, keep each blueprint's stages and gates and swap the
connections (the [New Pipeline Milestones](../../../00-start-here/08-new-pipeline-milestones-any-source-any-target.md)
show how for a connector the KB has not covered).

Each step in each `BUILD.md` is marked **PROVEN** (worked end to end in a real org, in an earlier non-generic form) or
**ADAPTED** (rewritten generically, checked offline only). Expect to fix a few ADAPTED steps on the first run.
