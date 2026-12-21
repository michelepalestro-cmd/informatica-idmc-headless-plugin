---
type: "IDMC Lesson"
title: "A large aggregation that runs on the Hosted Agent can fail on a small Secure Agent: keep the step that needs the Secure Agent in its own mapping"
description: "A mapping runs on one runtime."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-260"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A large aggregation that runs on the Hosted Agent can fail on a small Secure Agent: keep the step that needs the Secure Agent in its own mapping

A mapping runs on one runtime. When one flow needs the Secure Agent (cleanse or deduplicate need its Data Quality engine) and another does heavy aggregation, putting them in one mapping moves the aggregation onto the Secure Agent's memory. Keep the Data Quality-engine step in its own small mapping and leave memory-heavy flows on the Hosted Agent.

# Evidence

Merging an aggregation over about 720,000 groups with a deduplicate step forced the mapping onto a small Secure Agent; it failed with TE_7041 'Aggregate Error: Failed to allocate'; split back, the aggregation ran on the Hosted Agent (2026-10-29)[^evidence]

[^evidence]: Field evidence
