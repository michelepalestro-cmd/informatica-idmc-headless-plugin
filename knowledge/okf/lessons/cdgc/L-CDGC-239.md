---
type: "IDMC Lesson"
title: "ccgf-searchv2 ES: relationships are documents; core.resourceName does not exist"
description: "On `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-searchv2/api/v1/search` (Bearer JWT, `X-INFA-SEARCH-LANGUAGE: elasticsearch`, `Cookie: USER_SESSION=<sid>`), every hit has `elementType` OBJECT or RELATIONSHI…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-239"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ccgf-searchv2 ES: relationships are documents; core.resourceName does not exist

On `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-searchv2/api/v1/search` (Bearer JWT, `X-INFA-SEARCH-LANGUAGE: elasticsearch`, `Cookie: USER_SESSION=<sid>`), every hit has `elementType` OBJECT or RELATIONSHIP. Put `{"terms":{"elementType":["OBJECT"]}}` in `must` and classType in `filter`. Relationship hits carry `core.sourceIdentity`/`core.targetIdentity` and a `type` such as `com.infa.ccgf.models.governance.IClassTechnicalGlossaryBase` (term-asset), `relatedBusinessTermPolicy`, `relatedPolicyClassification`, `core.ClassifiedAs`, `core.DataSetDataFlow`, `core.DirectionalDataFlow`, `core.IClassStakeholder`, `asscProfileRunToRuleInstance`. Filtering on `core.resourceName` always returns 0: filter `core.origin` = the catalog source id. Failing rule occurrences: RuleInstance with `com.infa.ccgf.models.governance.thresholdResult` = 'not acceptable'. Refines [L-CDGC-081](../cdgc/L-CDGC-081.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
