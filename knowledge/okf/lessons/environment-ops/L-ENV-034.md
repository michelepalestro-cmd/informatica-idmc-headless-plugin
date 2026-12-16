---
type: "IDMC Lesson"
title: "The dbt image's entrypoint always runs dbt build"
description: "The official dbt Docker image's ENTRYPOINT runs `dbt build`, so a \"compile\" through the default entrypoint silently rebuilds live models."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-034"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The dbt image's entrypoint always runs dbt build

The official dbt Docker image's ENTRYPOINT runs `dbt build`, so a "compile" through the default entrypoint silently rebuilds live models. Override it (`docker run --entrypoint dbt <image> compile ...`) when harvesting compiled SQL, for example as a mapping spec.

# Evidence

Live tables rebuilt by an intended compile-only run[^evidence]

[^evidence]: Field evidence
