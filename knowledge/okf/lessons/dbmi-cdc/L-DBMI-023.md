---
type: "IDMC Lesson"
title: "Never set datatype rules on a BigQuery-target CDC task"
description: "DBMI datatype change rules (`datatypeChangeRules`; five spellings of `timestamptz` to STRING over three redeploys) did not take effect for a BigQuery target, and a half-applied rule (staging `_EXT` column STRING, target…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-023"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never set datatype rules on a BigQuery-target CDC task

DBMI datatype change rules (`datatypeChangeRules`; five spellings of `timestamptz` to STRING over three redeploys) did not take effect for a BigQuery target, and a half-applied rule (staging `_EXT` column STRING, target column TIMESTAMP) made the MERGE fail non-retriably, so the job died silently for about 2 hours. Recover by redeploying with `datatypeChangeRules=[]` (a new job id). Supersedes [L-DBMI-049](../dbmi-cdc/L-DBMI-049.md).

# Evidence

2-hour outage and recovery (2026-09-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-DBMI-049](../dbmi-cdc/L-DBMI-049.md)
