---
type: "IDMC Lesson"
title: "Source-control routes are flat under /public/core/v3 (no /sourceControl/ segment): checkout, checkin, undoCheckout, pull, pullByCommitHash, sourceControlAction, repositoryConnection, commitHistory, commit/{hash}, compare/{id}"
description: "The GPL CLI builds every Git call on the pod host as `/saas/public/core/v3/<verb>` with `INFA-SESSION-ID`: POST `checkout`, `checkin`, `undoCheckout`, `pull`, `pullByCommitHash`; GET `sourceControlAction/<id>`, `reposit…"
tags: ["migration", "route"]
x-idmc-id: "L-MIG-109"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Source-control routes are flat under /public/core/v3 (no /sourceControl/ segment): checkout, checkin, undoCheckout, pull, pullByCommitHash, sourceControlAction, repositoryConnection, commitHistory, commit/{hash}, compare/{id}

The GPL CLI builds every Git call on the pod host as `/saas/public/core/v3/<verb>` with `INFA-SESSION-ID`: POST `checkout`, `checkin`, `undoCheckout`, `pull`, `pullByCommitHash`; GET `sourceControlAction/<id>`, `repositoryConnection?projectIds=|projectNames=`, `commitHistory`, `commit/<hash>`; POST `compare/<objectId>`. It never uses a `/public/core/v3/sourceControl/...` prefix, which corroborates the flat paths recorded in the KB over the other CLI's `sourceControl/{checkout,checkin,pull,commit}` variant. checkin/checkout/undoCheckout bodies are `{"objects":[{"id":"<frsId>","includeContainerAssets":true}]}` (checkin adds `summary`, optional `description`). Another client calls `/public/core/v3/sourceControl/{checkout,checkin,pull,commit}`, but with no test, change note or live check behind it, while its verified routes all carry one: treat that form as unverified. Refines [L-MCP-137](../claire-mcp/L-MCP-137.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
