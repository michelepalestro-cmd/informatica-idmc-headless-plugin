---
type: "IDMC Lesson"
title: "Salesforce catalog source for lineage: ViewSetup and ViewRoles, then assign the connection"
description: "The Salesforce integration user behind the connection needs ViewSetup and ViewRoles."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-032"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce catalog source for lineage: ViewSetup and ViewRoles, then assign the connection

The Salesforce integration user behind the connection needs ViewSetup and ViewRoles. After the scan, assign the IDMC Salesforce connection in MCC > Configure > Lineage > Assign Connections so mapping tasks stitch to the Salesforce objects. The source holds the whole org schema (hundreds of standard objects), so downstream tooling should filter to the objects it uses.

# Evidence

CLAIRE showed a custom object with 23 upstream assets across 5 hops[^evidence]

[^evidence]: Field evidence
