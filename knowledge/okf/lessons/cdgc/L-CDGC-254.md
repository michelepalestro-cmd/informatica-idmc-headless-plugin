---
type: "IDMC Lesson"
title: "Policy lookup: search the Policy class, read selfAttributes, and label stated vs implied"
description: "Call search_assets(query=<domain>, filterSpec={classType:['com.infa.ccgf.models.governance.Policy']}, size=5), then get_asset_details(segments=[selfAttributes]) on hits for scope and constraints; on no match retry broad…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-254"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Policy lookup: search the Policy class, read selfAttributes, and label stated vs implied

Call search_assets(query=<domain>, filterSpec={classType:['com.infa.ccgf.models.governance.Policy']}, size=5), then get_asset_details(segments=[selfAttributes]) on hits for scope and constraints; on no match retry broader terms ('data protection', 'privacy'). Cross-reference sensitivity (PII means restricted handling, special category needs a lawful basis), never invent a policy, and label each as 'stated in policy <name>' or 'implied by classification'; absence is a NO_POLICY gap.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
