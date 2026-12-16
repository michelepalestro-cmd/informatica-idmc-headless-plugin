---
type: "IDMC Lesson"
title: "Intent taxonomy: 15 catalog intents with routing and per-intent call budgets"
description: "Intents: BROAD_DISCOVERY, AUTHORITY_COMPARE, FIELD_MEANING, FIELD_RELIABILITY (a named field), TRUST_ASSESSMENT (a dataset), FRESHNESS, RELATIONSHIPS, IMPACT_ANALYSIS, PROVENANCE, ROOT_CAUSE, OWNERSHIP, SENSITIVITY, POL…"
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-168"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Intent taxonomy: 15 catalog intents with routing and per-intent call budgets

Intents: BROAD_DISCOVERY, AUTHORITY_COMPARE, FIELD_MEANING, FIELD_RELIABILITY (a named field), TRUST_ASSESSMENT (a dataset), FRESHNESS, RELATIONSHIPS, IMPACT_ANALYSIS, PROVENANCE, ROOT_CAUSE, OWNERSHIP, SENSITIVITY, POLICY, SAFE_USAGE and COMPLIANCE_FLAG, each with signal words and a disambiguator. Route one intent directly, two intents both (primary first), zero or three-plus by signal score with BROAD_DISCOVERY as fallback; skip search when the prompt references assets already in state. Keep a discovery state (scope, assets with UUIDs, facts, gaps, relationships) and never re-fetch a stored UUID.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
