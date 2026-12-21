---
type: "IDMC Lesson"
title: "A RuleInstance's TechnicalDescription is copied from the rule specification and is read-only in the catalog"
description: "CLAIRE shows a rule's text from the RuleInstance attribute `com.infa.ccgf.models.governance.TechnicalDescription`."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-145"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A RuleInstance's TechnicalDescription is copied from the rule specification and is read-only in the catalog

CLAIRE shows a rule's text from the RuleInstance attribute `com.infa.ccgf.models.governance.TechnicalDescription`. Content PATCH rejects it on every segment (selfAttributes: 'not supported for business assets'; summary accepts only core.name and core.description; customAttributes: invalid). The value comes from the CDQ rule specification whose frsId is in `TechnicalRuleReference`: fix the description there ([L-DQ-094](../dq-profiling/L-DQ-094.md)). A catalog Data Quality re-run does NOT refresh existing instances (the text is copied once, when the instance is created, proven by two re-runs), so delete and re-create the affected instances (for example, re-accept the recommendation) to show the new text. Specs cloned from another org carry that org's wording into every answer.

# Evidence

3 PATCH segments refused with 400 (2026-09-30)[^evidence]

[^evidence]: Field evidence
