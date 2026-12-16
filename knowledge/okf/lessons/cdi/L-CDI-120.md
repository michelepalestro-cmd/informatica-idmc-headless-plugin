---
type: "IDMC Lesson"
title: "The consolidation plan shape: about 160 tasks to about 11 mappings, 10 taskflows to 3"
description: "The target design: - a parameterized ingest (a Dynamic Mapping Task, or a few multi-pipeline mappings) that reads each source once and writes typed landing, a STRING layer via an Expression, and a second store; - a gold…"
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-120"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The consolidation plan shape: about 160 tasks to about 11 mappings, 10 taskflows to 3

The target design: - a parameterized ingest (a Dynamic Mapping Task, or a few multi-pipeline mappings) that reads each source once and writes typed landing, a STRING layer via an Expression, and a second store; - a golden-record mapping (cleanse → lookup/dedupe → golden → reverse-ETL targets); - a DQ mapping (rule checks → Router → Aggregator scorecard); - facts and marts mappings with Joiners and Aggregators; - a SaaS sync mapping with targets in load order and external-ID relationships; - a file-ingest mapping (validation Expression → Router: valid → ready and post, invalid → quarantine). Three taskflows: batch, a second application, files. Keep the work in the warehouse with full pushdown where possible.

# Evidence

an audit plan; the first 11 mappings built and parity-green; the remaining folds were planned[^evidence]

[^evidence]: Field evidence
