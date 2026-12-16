---
type: "IDMC Lesson"
title: "exportPackage.chksum is a Java properties file: skip '#' header lines"
description: "A vendor-built package's `exportPackage.chksum` starts with `#` comment lines (a blank `#` and a `#<date>` timestamp) before the `<path>=<SHA-256 upper-case hex>` lines, with spaces in keys escaped as `\\ `, which is the…"
tags: ["migration", "fact"]
x-idmc-id: "L-MIG-122"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# exportPackage.chksum is a Java properties file: skip '#' header lines

A vendor-built package's `exportPackage.chksum` starts with `#` comment lines (a blank `#` and a `#<date>` timestamp) before the `<path>=<SHA-256 upper-case hex>` lines, with spaces in keys escaped as `\ `, which is the `java.util.Properties` store format. A checksum rewriter must keep or skip `#` lines rather than parse them as entries. That 2018 package also had no opaque object-hash lines, so do not assume every package has them. Refines [L-MIG-019](../migration/L-MIG-019.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
