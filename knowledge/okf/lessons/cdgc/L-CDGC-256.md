---
type: "IDMC Lesson"
title: "Safe-usage answers partition fields and restate the policy and approval gate"
description: "Partition fields into FORBIDDEN (meaning mismatch whose true meaning is sensitive, special category without lawful basis, true meaning differs from the intended use), CAUTION (ambiguous, PII needing consent, undocumente…"
tags: ["cdgc", "pattern"]
x-idmc-id: "L-CDGC-256"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Safe-usage answers partition fields and restate the policy and approval gate

Partition fields into FORBIDDEN (meaning mismatch whose true meaning is sensitive, special category without lawful basis, true meaning differs from the intended use), CAUTION (ambiguous, PII needing consent, undocumented but sensitive-sounding) and PERMISSIBLE (aligned term, no sensitivity). Add conditions (exclude RTBF, consent for contact fields, never segment on forbidden fields) and end with the applicable policy and the required owner approval, or 'no owner assigned, escalate'. For counts or lists, hand off to data exploration or give the exact join/anti-join SQL recipe.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
