---
type: "IDMC Lesson"
title: "Catalog rule occurrences: Target and Threshold must be numbers, and RuleType must be a platform dimension (no 'Conformity')"
description: "In the contentv2 RuleInstance publish (L-CDGC-161), `Target` and `Threshold` sent as strings were refused; JSON numbers published."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-215"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog rule occurrences: Target and Threshold must be numbers, and RuleType must be a platform dimension (no 'Conformity')

In the contentv2 RuleInstance publish ([L-CDGC-161](../cdgc/L-CDGC-161.md)), `Target` and `Threshold` sent as strings were refused; JSON numbers published. `RuleType` must be one of the dimensions the profiling service lists at /ruleOccurrence/ruleType: Accuracy, Validity, Completeness, Consistency, Uniqueness, Timeliness. 'Conformity' (a common DQ term) gives CONTENT_FAILED; map format checks to Validity. Keep the rule specification's own dimension consistent, or dashboards will show two names for one check. Refines [L-CDGC-161](../cdgc/L-CDGC-161.md).

# Evidence

CONTENT_FAILED with 'Conformity'; the occurrences of two sources published with numeric Target/Threshold and Validity (2026-10-17)[^evidence]

[^evidence]: Field evidence
