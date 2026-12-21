---
type: "IDMC Lesson"
title: "IDMC merge decisions and DQ results that no downstream step reads: tens of millions of routing decisions, a review queue of millions of pairs and over a hundred million rule-result rows changed nothing in the golden table"
description: "The IDMC pipeline wrote merge-or-review routing decisions with keep-apart rules, a steward review queue and per-rule DQ results, but the golden build re-derived duplicates with its own SQL rules, so two rule sets existe…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-087"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IDMC merge decisions and DQ results that no downstream step reads: tens of millions of routing decisions, a review queue of millions of pairs and over a hundred million rule-result rows changed nothing in the golden table

The IDMC pipeline wrote merge-or-review routing decisions with keep-apart rules, a steward review queue and per-rule DQ results, but the golden build re-derived duplicates with its own SQL rules, so two rule sets existed and the IDMC outputs were dead ends (only ad-hoc SELECTs read them). Before claiming IDMC masters a table, prove each IDMC output has a consumer: in query_log, look for INSERT ... SELECT statements whose `tables` include the decision table and whose target is a golden-stage table. Either make the IDMC decisions the input of the merge (then a short Post SQL fold, [L-CDI-273](../cdi/L-CDI-273.md)) or retire the IDMC step; compare IDMC and SQL decisions on one scope first. Refines [L-METHOD-043](../claude-method/L-METHOD-043.md).

# Evidence

Routing tens of millions of rows, review queue millions of rows, DQ rule rows over a hundred million; IDMC standardized facts WERE consumed (via one SQL facts table), routing and queue were not[^evidence]

[^evidence]: Field evidence
