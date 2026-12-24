---
type: "IDMC Lesson"
title: "Catalog-source searches include 'Reference Catalog Source' stubs: filter them before counting sources"
description: "A search on `core.Resource` returns, besides the sources you created, one auto-made entry per stitched connection or referenced endpoint (`core.resourceType` = `Reference Catalog Source`, no scan date, names like `<sour…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-280"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog-source searches include 'Reference Catalog Source' stubs: filter them before counting sources

A search on `core.Resource` returns, besides the sources you created, one auto-made entry per stitched connection or referenced endpoint (`core.resourceType` = `Reference Catalog Source`, no scan date, names like `<source>_<CONNECTION NAME>`). In one org they were 27 of 47. Drop that resource type when you list or count catalog sources, and keep them only when you are explaining a stitch.

# Evidence

47 core.Resource rows, 27 Reference Catalog Source stubs, 20 real sources (one org)[^evidence]

[^evidence]: Field evidence
