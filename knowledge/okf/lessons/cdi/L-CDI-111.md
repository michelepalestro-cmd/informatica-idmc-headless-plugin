---
type: "IDMC Lesson"
title: "Transformation and object naming convention"
description: "- Transformations: `EXP_` expression, `LKP_` lookup (it also marks a round-trip hotspot), `FIL_` filter (pair each with a reject path), `RTR_` router (prefer it over two filters), `JNR_`, `AGG_`, `SRT_`, `SRC_`, `TGT_`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-111"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Transformation and object naming convention

- Transformations: `EXP_` expression, `LKP_` lookup (it also marks a round-trip hotspot), `FIL_` filter (pair each with a reject path), `RTR_` router (prefer it over two filters), `JNR_`, `AGG_`, `SRT_`, `SRC_`, `TGT_`. - Objects: `m_` mapping, `mt_` mapping task, `wf_`/`tf_` taskflow, kept 1:1 and same-named. With a generator, the spec file is the reviewable artifact, and an export's IMF is the read-back.

# Evidence

Documented, not live-proven: reference convention; used consistently by a generator on 2026-09-29[^evidence]

[^evidence]: Field evidence
