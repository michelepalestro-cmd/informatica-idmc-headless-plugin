---
type: "IDMC Lesson"
title: "A term found by search but not linked to the column is a floating definition (TERM_NOT_WIRED)"
description: "When a glossary term was resolved by search rather than by the column's glossary segment, fetch get_asset_details(segments=[glossary]) on the relevant column."
tags: ["cdgc", "law"]
x-idmc-id: "L-CDGC-249"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A term found by search but not linked to the column is a floating definition (TERM_NOT_WIRED)

When a glossary term was resolved by search rather than by the column's glossary segment, fetch get_asset_details(segments=[glossary]) on the relevant column. Wired means the term appears there with curationStatus ACCEPTED (INFERRED is partial, REJECTED is zero); a term that exists but is not linked is reported as TERM_NOT_WIRED: still the tenant's meaning, but no steward has connected it to that data path. A description never substitutes for a linked term.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
