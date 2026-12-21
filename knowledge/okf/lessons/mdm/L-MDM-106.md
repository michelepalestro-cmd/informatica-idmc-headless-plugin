---
type: "IDMC Lesson"
title: "MDM SaaS Identifier field group: required-field dependencies and null matching"
description: "The Identifier field group is tied to DUNS SSN Validation (the only predefined rule specification in Customer 360 SaaS) and to the baseline match model, so its fields cannot simply be disabled."
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-106"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS Identifier field group: required-field dependencies and null matching

The Identifier field group is tied to DUNS SSN Validation (the only predefined rule specification in Customer 360 SaaS) and to the baseline match model, so its fields cannot simply be disabled. Disabling the rule specification removes the DQ dependencies but not the match one. Null matching is off by default, so records without identifiers skip that criterion and matching falls back to name, email, address and phone. There is no default-values feature in the File Import mapper.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
