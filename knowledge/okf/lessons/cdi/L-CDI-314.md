---
type: "IDMC Lesson"
title: "Lineage from mapping exports: resolve the IMF by templateId, never by file size or name prefixes"
description: "One third-party lineage extractor picks the largest `bin/*.bin` in a DTEMPLATE zip and classifies sources and targets by transformation name prefixes (`src_`, `tgt_`), which silently mislabels mappings that follow other…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-314"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Lineage from mapping exports: resolve the IMF by templateId, never by file size or name prefixes

One third-party lineage extractor picks the largest `bin/*.bin` in a DTEMPLATE zip and classifies sources and targets by transformation name prefixes (`src_`, `tgt_`), which silently mislabels mappings that follow other naming; it also calls a `/saas/api/v2/export` route that the v2 API does not have (export is v3). Resolve the mapping body through `mappingTemplate.json` `templateId` and `fileRecord.json` (type `IMFOBJECT`; `mappingPreviewFileRecordId` names the preview image), then read sources and targets from the IMF transformation classes and their connection bindings. The same code tolerates `mappingTemplate.json` as a bare array or as `{"value":[...],"Count":n}`. Refines [L-CDI-027](../cdi/L-CDI-027.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
