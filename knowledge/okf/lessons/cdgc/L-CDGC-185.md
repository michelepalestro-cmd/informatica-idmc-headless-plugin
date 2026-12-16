---
type: "IDMC Lesson"
title: "Catalog Data Quality on BigQuery skips every table that carries a decimal-input rule occurrence; score decimal rules through text-input twins"
description: "On a BigQuery catalog source, occurrences of string-input rule specifications on STRING columns scored, but a decimal-input occurrence bound to a NUMERIC column, a NUMERIC(18,4) column or a view column got no score, and…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-185"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog Data Quality on BigQuery skips every table that carries a decimal-input rule occurrence; score decimal rules through text-input twins

On a BigQuery catalog source, occurrences of string-input rule specifications on STRING columns scored, but a decimal-input occurrence bound to a NUMERIC column, a NUMERIC(18,4) column or a view column got no score, and the string occurrences of the same table were skipped with it; the run ended PARTIAL_COMPLETED without a message (0 of 7 occurrences on typed NUMERIC tables scored). Workaround: clone a string template into a 'text input' twin of each decimal rule (IS_NUMBER(LTRIM(RTRIM(x))) then TO_DECIMAL in the advanced script), write the figures as STRING columns in a snapshot table that holds no other occurrence, and bind the twins there; keep the original decimal rules in the CDI mapping that scores them. With the twins, 15 of 15 occurrences scored. This narrows [L-CDGC-170](../cdgc/L-CDGC-170.md): a typed view column scored on another warehouse, not on BigQuery.

# Evidence

6 of 15 and 8 of 15 occurrences scored in two runs before (2026-10-08); 15 of 15 after the twins (2026-10-08)[^evidence]

[^evidence]: Field evidence
