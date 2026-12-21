---
type: "IDMC Lesson"
title: "Catalog discovery round model: parallel searches, then details with a fast or slow path"
description: "Round 1 issues the topic search and every dimensional or fiscal term search in parallel."
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-166"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog discovery round model: parallel searches, then details with a fast or slow path

Round 1 issues the topic search and every dimensional or fiscal term search in parallel. If Round 1 already returned the column UUIDs you need, Round 2 runs the parent's details (hierarchy, selfAttributes, dataClassification, stakeholdership) and the per-column glossary checks together (2 rounds). Otherwise Round 2 fetches hierarchy, and Round 3 runs the glossary checks on the UUIDs it returned (3 rounds). Never re-search for a column the hierarchy already listed, and batch segments into one call per asset. Budgets per intent run from 0-1 calls (FRESHNESS, COMPLIANCE_FLAG) to 3-5 (BROAD_DISCOVERY, up to 10 on a first-turn fitness prompt).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
