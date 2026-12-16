---
type: "IDMC Lesson"
title: "Right-to-be-forgotten and consent checks before any contact use"
description: "For campaign, contact or targeting use, scan the hierarchy for RTBF, CONSENT, OPT_IN, OPT_OUT, DO_NOT_CONTACT, SUPPRESSION and ERASURE_FLAG columns and confirm each with [glossary, selfAttributes]."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-255"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Right-to-be-forgotten and consent checks before any contact use

For campaign, contact or targeting use, scan the hierarchy for RTBF, CONSENT, OPT_IN, OPT_OUT, DO_NOT_CONTACT, SUPPRESSION and ERASURE_FLAG columns and confirm each with [glossary, selfAttributes]. Guidance: RTBF means filter WHERE RTBF IS NULL OR FALSE before outreach; consent means contact only WHERE CONSENT = TRUE. If none exists, report a NO_COMPLIANCE_FLAG gap that must be escalated before the campaign, not just 'no flags found'.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
