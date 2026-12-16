---
type: "IDMC Lesson"
title: "An org policy can block service-account key creation"
description: "If `gcloud iam service-accounts keys create` produces a 0-byte file or fails, the Google org probably enforces `constraints/iam.disableServiceAccountKeyCreation`."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-27"}]
stale_after: "2026-10-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An org policy can block service-account key creation

If `gcloud iam service-accounts keys create` produces a 0-byte file or fails, the Google org probably enforces `constraints/iam.disableServiceAccountKeyCreation`. Grant the BigQuery roles to the service account attached to the agent VM (with the cloud-platform scope) and plan the IDMC connection around that identity; the VM authenticated to BigQuery through the metadata server, but an IDMC connection using it was not proven in these sources.

# Evidence

VM authenticated to BigQuery with a metadata token and no key (2026-06-27)[^evidence]

[^evidence]: Field evidence
