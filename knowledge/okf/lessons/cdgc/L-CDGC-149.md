---
type: "IDMC Lesson"
title: "Leftover connector temp views get cataloged and show up in CLAIRE's lineage answers"
description: "A `Temp_View<epoch-ms>` left behind by an aborted query-source run (L-CDI-160), six days old, was cataloged by a rescan and appeared as one of three downstream dependents of a curated table in CLAIRE's impact answer."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-149"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Leftover connector temp views get cataloged and show up in CLAIRE's lineage answers

A `Temp_View<epoch-ms>` left behind by an aborted query-source run ([L-CDI-160](../cdi/L-CDI-160.md)), six days old, was cataloged by a rescan and appeared as one of three downstream dependents of a curated table in CLAIRE's impact answer. Back up its DDL, drop it in the warehouse and rescan the source with Metadata Change Option = Delete ([L-CDGC-028](../cdgc/L-CDGC-028.md)); it left CLAIRE's answer after the rescan. List `Temp_View%` objects before any rescan that users will query.

# Evidence

The view listed as a downstream dependent, then gone after the drop and a rescan[^evidence]

[^evidence]: Field evidence
