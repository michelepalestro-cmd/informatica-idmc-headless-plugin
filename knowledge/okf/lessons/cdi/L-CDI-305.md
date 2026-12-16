---
type: "IDMC Lesson"
title: "Pushdown would not rescue a mapping-based master on ClickHouse: SQL ELT is proven only within one warehouse family, and Cleanse, Verifier, Deduplicate and cloud address verification never push down"
description: "Asked whether enabling pushdown would have closed the gap with native SQL: full SQL ELT is documented and proven only when source and target share an ecosystem (BigQuery to BigQuery, L-CDI-043/L-CDI-202), and nothing sh…"
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-305"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Pushdown would not rescue a mapping-based master on ClickHouse: SQL ELT is proven only within one warehouse family, and Cleanse, Verifier, Deduplicate and cloud address verification never push down

Asked whether enabling pushdown would have closed the gap with native SQL: full SQL ELT is documented and proven only when source and target share an ecosystem (BigQuery to BigQuery, [L-CDI-043](../cdi/L-CDI-043.md)/[L-CDI-202](../cdi/L-CDI-202.md)), and nothing shows pushdown generating ClickHouse SQL through the JDBC V2 connector. Even where it works, only set work (joins, survivorship aggregations, match keys, routing) pushes down; the DQ engine steps run in the agent's engine and address verification is a cloud service call either way. Plan ClickHouse mastering as agent mode: incremental volume, tuned JDBC writes ([L-CDI-262](../cdi/L-CDI-262.md)) and a Post SQL fold. For certainty, test pushdown once on a copy of one task and look for generated SQL in the session log. Refines [L-CDI-043](../cdi/L-CDI-043.md).

# Evidence

Not probed live (would need a task change); KB evidence only; measured agent-mode gap 10-100x on full rebuilds[^evidence]

[^evidence]: Field evidence
