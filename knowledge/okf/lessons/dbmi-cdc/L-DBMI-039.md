---
type: "IDMC Lesson"
title: "DBMI offered no Microsoft Fabric Data Warehouse target (July 2026)"
description: "The DBMI CLI rejected a Fabric target with `No enum constant com.informatica.dbmicli.domain.Vendor.FABRIC`."
tags: ["dbmi-cdc", "wall"]
x-idmc-id: "L-DBMI-039"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-07"}]
stale_after: "2026-11-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI offered no Microsoft Fabric Data Warehouse target (July 2026)

The DBMI CLI rejected a Fabric target with `No enum constant com.informatica.dbmicli.domain.Vendor.FABRIC`. Recheck the target list for your release; otherwise use CDI mapping tasks (the Fabric DW connector is a valid mapping target) or land files for Fabric to read.

# Evidence

dbmicli error text (2026-07-06)[^evidence]

[^evidence]: Field evidence
