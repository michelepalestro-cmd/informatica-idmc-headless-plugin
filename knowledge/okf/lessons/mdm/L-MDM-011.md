---
type: "IDMC Lesson"
title: "Read MDM entitlement from privileges, roles and design objects; entitlement is not reachability"
description: "MDM entitlement shows as privileges (CRUD on `mdm.asset.be`, `.srcsystem`, `.hierarchy`, `.relationship`, `.jobdef`, `.appmodel`; `execute.mdm.flows`; `manage.mdm.jobs` and `manage.mdm.schedules`) in the identity Login'…"
tags: ["mdm", "overturned"]
x-idmc-id: "L-MDM-011"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-27"}]
stale_after: "2026-11-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read MDM entitlement from privileges, roles and design objects; entitlement is not reachability

MDM entitlement shows as privileges (CRUD on `mdm.asset.be`, `.srcsystem`, `.hierarchy`, `.relationship`, `.jobdef`, `.appmodel`; `execute.mdm.flows`; `manage.mdm.jobs` and `manage.mdm.schedules`) in the identity Login's `effectivePrivileges`, roles such as MDM Designer and Customer 360 Data Steward, Manager and Analyst, and `MDM_*` or BUSINESS_ENTITY design objects in `GET /public/core/v3/objects`. The login `products[]` list is only a label. An org can hold 83 MDM privileges and still have no reachable deploy route: probe routes separately. Supersedes [L-MDM-066](../mdm/L-MDM-066.md).

# Evidence

privileges, roles and 97 MDM design objects read (2026-07-04 to 2026-07-27)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-066](../mdm/L-MDM-066.md)
