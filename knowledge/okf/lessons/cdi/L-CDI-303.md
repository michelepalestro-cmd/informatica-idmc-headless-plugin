---
type: "IDMC Lesson"
title: "Tableau V3 target: an invalid targetOperation in the plain attribute is silently ignored, the writer uses Create, and the second run fails 403007"
description: "Setting `targetOperation` = `Replace` in the writer's operation and runtime attribute sets (without the `targetOperation$` parameter form) raised no error at import or validation; the deployed mapping still showed Repla…"
tags: ["cdi", "gotcha", "TABLEAUV3_10000"]
x-idmc-id: "L-CDI-303"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau V3 target: an invalid targetOperation in the plain attribute is silently ignored, the writer uses Create, and the second run fails 403007

Setting `targetOperation` = `Replace` in the writer's operation and runtime attribute sets (without the `targetOperation$` parameter form) raised no error at import or validation; the deployed mapping still showed Replace, but the session ran with Create. The first run published; every later run failed in the 'Tableau Rest Runner' step with Tableau error 403007 because the data source already existed. Putting the same bad value in `targetOperation$` fails fast instead ('Exception occurred while converting [targetOperation$] value [Replace] to [Parameter]'). The adapter only knows create/append/overwrite: use `Overwrite` in both forms, and check the session log line 'Target Operation - ...' (TABLEAUV3_10000) to see what the writer actually used. Refines [L-CDI-251](../cdi/L-CDI-251.md).

# Evidence

Mapping JSON read back with Replace; session log TABLEAUV3_10000 '[FATAL] Utils : Tableau Rest Runner: Error Code: 403007'; adapter class strings list create/append/overwrite; Overwrite runs repeated and overwrote the same data source id (2026-10-19)[^evidence]

[^evidence]: Field evidence
