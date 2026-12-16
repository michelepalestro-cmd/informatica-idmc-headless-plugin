---
type: "IDMC Lesson"
title: "Post-mortem of a home-grown MDM built with IDMC mappings: it worked on one pilot scope and was abandoned at full scale for design reasons, not because mappings cannot master"
description: "A master built with IDMC transformations (Cleanse/Verifier, Rule Specifications, match on sorted input, sorted-Aggregator survivorship, Router to a review queue) was proven on single pilot scopes, then replaced by plain…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-086"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Post-mortem of a home-grown MDM built with IDMC mappings: it worked on one pilot scope and was abandoned at full scale for design reasons, not because mappings cannot master

A master built with IDMC transformations (Cleanse/Verifier, Rule Specifications, match on sorted input, sorted-Aggregator survivorship, Router to a review queue) was proven on single pilot scopes, then replaced by plain SQL when scaled to close to a hundred million entities. The costly mistakes, in order: (1) full rebuilds instead of incremental; (2) jumping from a pilot of a few hundred thousand rows to full scale without a sizing step; (3) several competing golden builds within two weeks instead of one owner evolving one pipeline; (4) logic as SQL text, first in mapping source queries, then outside IDMC; (5) one copy per scope (over a hundred mappings/tasks) instead of one parameterized mapping, with one scope re-run about 11 times; (6) tuned JDBC write settings not carried into new mappings; (7) matching on blank standardized keys; (8) gates measured but never allowed to stop a publish; (9) IDMC merge decisions computed and never consumed; (10) rules prototyped in Python/SQL and never ported back; (11) orchestration by AI coding sessions (reaped after 120 min idle) instead of a scheduled IDMC taskflow; (12) no budget for jobs and paid calls. Use the list as a pre-scale checklist. Refines [L-MDM-081](../mdm/L-MDM-081.md).

# Evidence

Pilot-scope results: a few million source records -> as many masters with 0 diffs on single-source masters (golden step 13-38 min); identity matching of a few hundred thousand rows with 0 wrong merges in 939 checked pairs; full-scale IDMC standardization of a few hundred million rows in 5.8 h; the full master then built by thousands of plain-SQL statements[^evidence]

[^evidence]: Field evidence
