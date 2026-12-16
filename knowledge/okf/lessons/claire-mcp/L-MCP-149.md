---
type: "IDMC Lesson"
title: "Business-user contract: JSON response shape and freshness, DQ and metric-version thresholds"
description: "The vendor contract emits governance (catalog | assisted | mixed), answer rows/unit/shape, terms (owner, certified, version, effective_from), sources (certified, dq, refreshed, freshness_sla, pii, classification), filte…"
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-149"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Business-user contract: JSON response shape and freshness, DQ and metric-version thresholds

The vendor contract emits governance (catalog | assisted | mixed), answer rows/unit/shape, terms (owner, certified, version, effective_from), sources (certified, dq, refreshed, freshness_sla, pii, classification), filters, query, candidates, issues, cost_estimate, session_hints and audit_ref. Warn above the answer when refreshed age exceeds freshness_sla, downgrade to 'low-confidence result' when any source dq < 0.90, mark a break-in-series when a comparison crosses a metric's effective_from, and label in-flight periods 'to date'. An ambiguous measure resolves to a catalog-stated default with the alternative offered, otherwise ask once with 2-3 candidates.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
