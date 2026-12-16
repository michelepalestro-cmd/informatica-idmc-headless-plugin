---
type: "IDMC Lesson"
title: "Create DQ rule occurrences through the xlsx import, not the asset POST"
description: "One community client reports that POST .../data360/content/v1/assets rejects selfAttributes for RuleInstance and that the import endpoint rejects CSV for that class, so it writes a one-sheet xlsx ('Data Quality Rule Occ…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-262"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create DQ rule occurrences through the xlsx import, not the asset POST

One community client reports that POST .../data360/content/v1/assets rejects selfAttributes for RuleInstance and that the import endpoint rejects CSV for that class, so it writes a one-sheet xlsx ('Data Quality Rule Occurrence') whose headers are core.externalId, core.name, com.infa.ccgf.models.governance.MeasuringMethod/Threshold/Target/RuleType/Criticality..., 'Primary Data Element' (the column's externalId) and Operation Create. PARTIAL_COMPLETED is expected when some rows match no scanned column; occurrences need a completed metadata scan first. An alternative is the contentv2 publish of [L-CDGC-161](../cdgc/L-CDGC-161.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
