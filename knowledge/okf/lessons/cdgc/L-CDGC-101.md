---
type: "IDMC Lesson"
title: "No IDMC connector reads CDGC metadata: catalog feeds are external scripts"
description: "CDI has no connector that reads CDGC catalog metadata, so a feed that lands catalog facts (coverage, classifications, glossary) in a warehouse must be a script over the REST APIs: read-only, one scheduled writer, creden…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-101"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No IDMC connector reads CDGC metadata: catalog feeds are external scripts

CDI has no connector that reads CDGC catalog metadata, so a feed that lands catalog facts (coverage, classifications, glossary) in a warehouse must be a script over the REST APIs: read-only, one scheduled writer, credentials in a 0600 file. Treat the catalog as eventually consistent with its sources (a freshness contract such as structure within a day, profiles and DQ within an hour) and read the operational store when you need live truth.

# Evidence

Coverage feed code; exporter runbook[^evidence]

[^evidence]: Field evidence
