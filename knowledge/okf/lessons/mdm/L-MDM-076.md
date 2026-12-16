---
type: "IDMC Lesson"
title: "Confirm condo unit -> building hierarchy from postal verification, not from inferred memberships"
description: "Inferred unit-in-building memberships (same address, review status) do not satisfy a serving gate that needs a confirmed parent."
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-076"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Confirm condo unit -> building hierarchy from postal verification, not from inferred memberships

Inferred unit-in-building memberships (same address, review status) do not satisfy a serving gate that needs a confirmed parent. A rule that holds up: when address verification confirms the unit (delivery point quality plus the same sub-building token), the unit belongs to the building at its verified premise; build the building id from the verified premise without the unit plus ZIP5 (for example a hash of it), write one confirmed unit_in_building relationship row per unit from the golden-record mapping (a third Router group), keep the inferred membership as evidence in the row, and hold units without a verified unit (code it, e.g. CONDO_PARENT_UNCONFIRMED). Land parcels need the opposite rule: no deliverable address is expected, so certify them as non-postal with the assessor parcel record and coordinates as existence evidence instead of failing them. Newer evidence: [L-MDM-089](../mdm/L-MDM-089.md).

# Evidence

Applied to one regional dataset's inferred memberships and land parcels: the premise rule confirmed the unit memberships it could, and land parcels moved from failed to non-postal certified (2026-11-01)[^evidence]

[^evidence]: Field evidence
