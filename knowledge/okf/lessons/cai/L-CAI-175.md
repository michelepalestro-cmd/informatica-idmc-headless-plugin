---
type: "IDMC Lesson"
title: "How CAI assets reference each other: a dependency-extraction recipe for export packages"
description: "Scan `rep:Entry/*` of each item: (1) any `field` or `parameter` with `type=\"reference\"` or `\"objectlist\"` has `options/option[@name='referenceTo']` = `$po:<processObject>` or `<connection>:<object>` plus `option[@name='…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-175"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# How CAI assets reference each other: a dependency-extraction recipe for export packages

Scan `rep:Entry/*` of each item: (1) any `field` or `parameter` with `type="reference"` or `"objectlist"` has `options/option[@name='referenceTo']` = `$po:<processObject>` or `<connection>:<object>` plus `option[@name='guid']` = the target GUID; (2) subprocess and embedded-guide steps are `<subflow>` or `<callProcess>` with `<subflowGUID>` and `<subflowPath>`; (3) service steps are `<service><serviceName>` = `<connection>:<action>` or a bare process name, with `<serviceGUID>`; (4) Create steps name `<create><entityName><connection>:<Object>`; (5) a connection points at its connector via `<businessConnector|soaConnector|javaConnector uuid=... connectorPath=...>` and the connector item is the one whose `rep:Entry/*/@uuid` matches. Guard recursion with a parent stack (cycles happen) and report missing or ambiguous names.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
