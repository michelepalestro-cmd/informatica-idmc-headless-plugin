---
type: "IDMC Lesson"
title: "Link catalog assets with a relationship-segment PATCH; 409 means already linked"
description: "PATCH .../data360/content/v1/assets/<referenceId>?scheme=external with [{\"operation\":\"add\",\"segment\":\"relationship\",\"items\":[{\"fromExternalIdentity\":\"<from>\",\"toExternalIdentity\":\"<to>\",\"association\":\"com.infa.ccgf.mode…"
tags: ["cdgc", "route", "409"]
x-idmc-id: "L-CDGC-261"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Link catalog assets with a relationship-segment PATCH; 409 means already linked

PATCH .../data360/content/v1/assets/<referenceId>?scheme=external with [{"operation":"add","segment":"relationship","items":[{"fromExternalIdentity":"<from>","toExternalIdentity":"<to>","association":"com.infa.ccgf.models.governance.relatedRuleTemplateRuleInstance"}]}] links a DQ rule template to an occurrence; operation 'remove' unlinks, and 409 means the link exists. Templates link to new occurrences automatically only when Enable Automation is true. The same shape with association asscParentDataElementRuleInstance sets an occurrence's Primary Data Element (column external id).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
