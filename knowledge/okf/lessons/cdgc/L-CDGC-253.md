---
type: "IDMC Lesson"
title: "Sensitivity checks: drill into ambiguous column names for hidden special-category meaning"
description: "Read dataClassification; empty is an UNCLASSIFIED gap."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-253"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sensitivity checks: drill into ambiguous column names for hidden special-category meaning

Read dataClassification; empty is an UNCLASSIFIED gap. Assess fields by glossary as well: RESTRICTED (race, religion, gender, ethnicity, health), PERSONAL (SSN, email, phone, DOB, name, address), SAFE (city, country, job, product category). Fetch the glossary of benign-looking geo or code columns (REGION, AREA, CODE, CATEGORY, TYPE): the vendor's example is REGION linked to a 'Religion' term, a HIDDEN_SENSITIVITY special-category finding. Label inferred assessments 'inferred from field names/glossary, confirm with the DPO'. Refines [L-MCP-129](../claire-mcp/L-MCP-129.md).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
