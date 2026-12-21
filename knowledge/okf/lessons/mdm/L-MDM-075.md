---
type: "IDMC Lesson"
title: "Deterministic property match: never merge on parcel or address alone; sort in the warehouse, assign masters with variable ports"
description: "Same parcel is not same property (condo units share one parcel; some state feeds reuse parcel numbers across counties) and same address is not same property (house plus vacant lot, units with no unit number)."
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-075"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Deterministic property match: never merge on parcel or address alone; sort in the warehouse, assign masters with variable ports

Same parcel is not same property (condo units share one parcel; some state feeds reuse parcel numbers across counties) and same address is not same property (house plus vacant lot, units with no unit number). A safe automatic merge key for property records is state + ZIP5 + normalized parcel + normalized address + unit + class; everything else stays its own master. Read the observations ordered by that key in the warehouse (no DTM sorter cache), recompute the key visibly in an Expression, and carry the first id of each key run in variable ports (`v_master = IIF(key changed, id, v_master)`). If the warehouse and the Expression ever normalize differently a group is only split (a missed merge), never merged wrongly. Write one cross-reference row per source observation (confirmed / merged) so survivorship reads only the cross-reference. Refined ([L-MDM-122](../mdm/L-MDM-122.md)): compare the source id by its raw bytes inside its region and sub-region scope; stripping internal spaces merged distinct fixed-width ids, and ids equal only after trim or upper-casing were different records. Exact name parts are safe; fuzzy similarity on street or place names is not ([L-MDM-121](../mdm/L-MDM-121.md): 2 of 12 fuzzy-name pairs were true).

# Evidence

Measured on one regional dataset of a few million records: tens of thousands of shared-address groups were all distinct parcels and tens of thousands of shared-parcel groups were condos; the key merged none of them (2026-11-01)[^evidence]

[^evidence]: Field evidence
