---
type: "IDMC Lesson"
title: "Set MSYS_NO_PATHCONV=1, or run from cmd, for the bq and gcloud wrappers"
description: "An early fix for false gate failures set `MSYS_NO_PATHCONV=1` for the bq/gcloud wrapper calls."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-053"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
status: "deprecated"
superseded_by: "/lessons/environment-ops/L-ENV-017.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Set MSYS_NO_PATHCONV=1, or run from cmd, for the bq and gcloud wrappers

An early fix for false gate failures set `MSYS_NO_PATHCONV=1` for the bq/gcloud wrapper calls. Later tooling maps and the September az work showed the wrappers and the az launcher break with it set: export it only for IDMC REST helpers, never globally. Was believed 2026-07-04; overturned by [L-ENV-017](../environment-ops/L-ENV-017.md).

# Evidence

Early gate fix[^evidence]

[^evidence]: Field evidence
