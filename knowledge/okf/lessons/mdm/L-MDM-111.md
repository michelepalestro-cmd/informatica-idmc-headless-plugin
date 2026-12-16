---
type: "IDMC Lesson"
title: "MDM SaaS DQ rule severities and DaaS verification entitlements"
description: "Rule severity Information or Warning lets users save in the UI; Error blocks UI saves unless error remediation is enabled, and rejects on ingress only when 'Reject records that fail validation' is set."
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-111"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS DQ rule severities and DaaS verification entitlements

Rule severity Information or Warning lets users save in the UI; Error blocks UI saves unless error remediation is enabled, and rejects on ingress only when 'Reject records that fail validation' is set. Trust downgrade is a per-association percentage applied on load regardless of severity. Address Verification is predefined but disabled by default on blank-canvas entities and needs the DaaS license file uploaded (without it, ingress fails at load); phone and email verification are separate entitlements.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
