---
type: "IDMC Lesson"
title: "Before deleting or keeping a cloud app stack, check what it really runs: a container on the platform's quickstart image is a placeholder, not a deployment"
description: "A resource group that looked like a full duplicate deployment (web app, container app, Postgres, serverless document DB, key vault, storage) had no IDMC footprint at all, and its container app ran `mcr.microsoft.com/k8s…"
tags: ["environment-ops", "pattern"]
x-idmc-id: "L-ENV-128"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-16"}]
stale_after: "2027-01-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before deleting or keeping a cloud app stack, check what it really runs: a container on the platform's quickstart image is a placeholder, not a deployment

A resource group that looked like a full duplicate deployment (web app, container app, Postgres, serverless document DB, key vault, storage) had no IDMC footprint at all, and its container app ran `mcr.microsoft.com/k8se/quickstart:latest`, the platform's hello-world image. Before a keep or delete decision, inspect each compute resource's image or package, its app settings for IDMC connection references, and the resource-group tags (purpose, keep markers), and inventory its data stores first because deletion is irreversible. When ownership is unclear, label both sides with additive tags (legacy/new, which one holds the IDMC connection) instead of deleting.

# Evidence

2026-09-16: 8 resource groups, 62 resources, 1 VM; the duplicate stack's container image was the quickstart placeholder[^evidence]

[^evidence]: Field evidence
