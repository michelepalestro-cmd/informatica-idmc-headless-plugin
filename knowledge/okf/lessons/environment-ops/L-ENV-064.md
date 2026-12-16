---
type: "IDMC Lesson"
title: "A Google Workspace Cloud session-control policy expires BigQuery OAuth credentials in BI tools every N hours"
description: "When every BI connection to BigQuery uses one person's Google OAuth credential, a Workspace 'Google Cloud session control' reauthentication policy (for example 16 h) cuts every live dashboard at the same moment, and the…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Google Workspace Cloud session-control policy expires BigQuery OAuth credentials in BI tools every N hours

When every BI connection to BigQuery uses one person's Google OAuth credential, a Workspace 'Google Cloud session control' reauthentication policy (for example 16 h) cuts every live dashboard at the same moment, and the same policy lapses the person's gcloud CLI login. Fixes: an admin unticks Require reauthentication, or marks the BI app (and the Cloud SDK) Trusted and exempts trusted apps; otherwise serve extracts so pages survive the cut: a service-account BigQuery credential cannot be attached headless in Tableau Cloud ([L-ENV-080](../environment-ops/L-ENV-080.md)), but a host-built extract push needs no BI-side warehouse credential at all ([L-ENV-081](../environment-ops/L-ENV-081.md)).

# Evidence

all BigQuery views failed with 'refresh token expired' ~16 h after each re-add[^evidence]

[^evidence]: Field evidence
