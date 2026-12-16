---
type: "IDMC Lesson"
title: "Transient GCS-staging 5001 errors on parallel BigQuery runs"
description: "Launching many BigQuery-staged tasks in parallel produced transient GCS-staging errors (`5001` with 409/404) that cleared on a serial retry."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-130"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Transient GCS-staging 5001 errors on parallel BigQuery runs

Launching many BigQuery-staged tasks in parallel produced transient GCS-staging errors (`5001` with 409/404) that cleared on a serial retry. Sometimes the data still landed. Check the target row count before treating a 5001 as a real failure.

# Evidence

rows present despite the error; serial retries cleared it[^evidence]

[^evidence]: Field evidence
