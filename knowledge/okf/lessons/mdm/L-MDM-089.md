---
type: "IDMC Lesson"
title: "Condo units without a unit number collapse onto one served address: gate on no duplicate (address, ZIP, unit) among served rows and recover units before matching"
description: "In a property master, hundreds of thousands of served rows shared a standardized address with a blank unit number across different parcels, and tens of thousands more shared both the address and the parcel (condo units…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-089"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Condo units without a unit number collapse onto one served address: gate on no duplicate (address, ZIP, unit) among served rows and recover units before matching

In a property master, hundreds of thousands of served rows shared a standardized address with a blank unit number across different parcels, and tens of thousands more shared both the address and the parcel (condo units that lost their unit). Address-only match keys either merge distinct units or leave visible duplicates; a rule that unit-less units must not be served had been written but was not enforced. Gate: group served rows by region, ZIP, house number, street, suffix and unit and fail on any group > 1. Recover units by cleansing the source unit field, verifying it, and placing units under their building by parcel ([L-MDM-076](../mdm/L-MDM-076.md)). Check first whether the sources carry units at all. Refines [L-MDM-076](../mdm/L-MDM-076.md).

# Evidence

Blank unit + different parcels: hundreds of thousands of groups and rows; blank unit + same parcel: tens of thousands; unit set + different parcel: about ten thousand groups; the old table had more; one address repeated 53 times[^evidence]

[^evidence]: Field evidence
