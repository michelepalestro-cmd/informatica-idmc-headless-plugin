---
type: "IDMC Lesson"
title: "Microsoft Fabric catalog-source type, and types without a Data Quality capability"
description: "The type for a Fabric warehouse is \"Microsoft Fabric Data Warehouse\" (connectorGuid `com.informatica.adapter.fabricdw`), one of three native Fabric types in the MCC picker; no extra entitlement was needed."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Microsoft Fabric catalog-source type, and types without a Data Quality capability

The type for a Fabric warehouse is "Microsoft Fabric Data Warehouse" (connectorGuid `com.informatica.adapter.fabricdw`), one of three native Fabric types in the MCC picker; no extra entitlement was needed. A type's `typeCapabilities` may not include Data Quality at all: in one org the Fabric source could not be DQ-scored while the PostgreSQL sources could.

# Evidence

MCC picker listing; typeCapabilities inspection[^evidence]

[^evidence]: Field evidence
