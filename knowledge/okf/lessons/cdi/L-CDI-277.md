---
type: "IDMC Lesson"
title: "Advanced (Spark) mode for document parsing: the limits the October 2026 documentation sets"
description: "Check these documented limits before you plan CLAIRE document parsing on an advanced cluster."
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-277"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Advanced (Spark) mode for document parsing: the limits the October 2026 documentation sets

Check these documented limits before you plan CLAIRE document parsing on an advanced cluster. A local advanced cluster needs at least 8 vCPU, 32 GB memory and a 100 GB root disk (20 GB for /var, 30 GB for /tmp). A resource shortfall fails the advanced job and also the jobs already running on that agent. The 'Document' format returns only the file's text (it is meant for chunking and embeddings) and applies no CLAIRE model. The 'Claire' (Discover Structure) format outputs nested fields, which a Rule Specification does not accept, so a Hierarchy Processor must flatten them first. In advanced mode a Structure Parser cannot give relational output. The catalog extracts advanced mappings only with these transformations: Mapplet, Aggregator, Sorter, Expression, Filter, Joiner, Lookup, Normalizer, Rank, Router, Sequence, Union and AccessPolicy. A Structure Parser or Rule Specification step can therefore drop out of lineage. When lineage must show the parse and the rules, or the agent is small, parse in a standard mapping on a Secure Agent ([L-AGENT-104](../agent/L-AGENT-104.md)).

# Evidence

documented: Data Integration Advanced Clusters guide and the connector and lineage guides, October 2026, read while planning an in-place PDF read on a 2 vCPU / 16 GB agent (2026-10-26)[^evidence]

[^evidence]: Field evidence
