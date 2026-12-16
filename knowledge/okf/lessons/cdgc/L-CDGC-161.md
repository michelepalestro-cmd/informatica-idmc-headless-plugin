---
type: "IDMC Lesson"
title: "Create a catalog Data Quality rule occurrence headless: contentv2 publish of a RuleInstance plus its column relationship, then sync"
description: "`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/publish` with the identity headers plus `X-INFA-PRODUCT-ID: CDGC` (without it: 500 'Required request header X-INFA-PRODUCT-ID') and two items: a…"
tags: ["cdgc", "route", "500"]
x-idmc-id: "L-CDGC-161"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create a catalog Data Quality rule occurrence headless: contentv2 publish of a RuleInstance plus its column relationship, then sync

`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/publish` with the identity headers plus `X-INFA-PRODUCT-ID: CDGC` (without it: 500 'Required request header X-INFA-PRODUCT-ID') and two items: an OBJECT INSERT of type `com.infa.ccgf.models.governance.RuleInstance` with a provisional `identity` (`identityType` PROVISIONAL) whose attributes (each prefixed `com.infa.ccgf.models.governance.`) are `RuleType` (the dimension, e.g. Validity), `TechnicalDescription`, `MeasuringMethod` InformaticaCloudDataQuality, `Criticality`, `Target`, `Threshold`, `Frequency` null, `ruleInputPortName`, `ruleOutputPortName` and `TechnicalRuleReference` (the rule specification's frsId), plus `core.name`, `core.description` and `core.origin` (the catalog source id); and a RELATIONSHIP INSERT of type `com.infa.ccgf.models.governance.asscParentDataElementRuleInstance` from the column's external id (`sourceIdentityType` EXTERNAL) to the provisional id (`targetIdentityType` PROVISIONAL). It returns 207 with a 201 per item, the new `DQO-<n>` id and its internal id. Then `POST .../ccgf-ruleautomation/api/v1/dataQuality/sync` with `["<internal id>"]` answers PASSED. This is the request the asset form (New > Business Rules > Data Quality Rule Occurrence > Create) sends; take the port names and the description from [L-DQ-109](../dq-profiling/L-DQ-109.md). Scores appear after the source's Data Quality capability runs.

# Evidence

the UI request captured once and replayed for nine column bindings: 207 with 201 per item, sync PASSED, all ten found by a class search[^evidence]

[^evidence]: Field evidence
