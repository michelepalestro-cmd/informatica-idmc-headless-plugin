---
type: "IDMC Lesson"
title: "Attribute-level survivorship in one sorted Aggregator: FIRST(value, condition) per attribute group"
description: "Read the observations ordered by master id, newest first (warehouse ORDER BY), set the Aggregator to Sorted Input (`inputSorted=true` + advanced `Sorted Input=true`) grouped by the master id, and give each golden attrib…"
tags: ["cdi", "pattern"]
x-idmc-id: "L-CDI-263"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Attribute-level survivorship in one sorted Aggregator: FIRST(value, condition) per attribute group

Read the observations ordered by master id, newest first (warehouse ORDER BY), set the Aggregator to Sorted Input (`inputSorted=true` + advanced `Sorted Input=true`) grouped by the master id, and give each golden attribute `FIRST(value, NOT ISNULL(value))` (text: `LENGTH(LTRIM(RTRIM(v))) > 0`) = most recent non-null value. Use the same anchor condition for companion fields so they come from one observation (`FIRST(tax_year, NOT ISNULL(assessed_value))`), and `FIRST(record_id, <anchor>)` for per-group field lineage. The Aggregator streams (no group cache): a few million masters from as many observations in 13 min including rule specifications and two targets. Non-grouped input ports leave the Aggregator with the last row's value, so name every output port distinctly.

# Evidence

Golden-record mapping run green on a few million observations -> slightly fewer masters; lineage ids checked against source rows[^evidence]

[^evidence]: Field evidence
