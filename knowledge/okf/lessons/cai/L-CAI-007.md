---
type: "IDMC Lesson"
title: "Unpublish with asset/v1/unpublish, dependents first: process, then app connection, then service connector"
description: "`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/unpublish` with the publish headers and `{\"data\":{\"type\":\"unpublish\",\"attributes\":{\"assetPaths\":[\"Explore/<project>/<folder>/<name>.<TYPE>.xml\"]…"
tags: ["cai", "overturned"]
x-idmc-id: "L-CAI-007"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Unpublish with asset/v1/unpublish, dependents first: process, then app connection, then service connector

`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/unpublish` with the publish headers and `{"data":{"type":"unpublish","attributes":{"assetPaths":["Explore/<project>/<folder>/<name>.<TYPE>.xml"]}}}` returns a job id; poll `/active-bpel/asset/v1/unpublish/<id>/Status`. Unpublish processes first, then app connections, then service connectors: unpublishing an asset that something still depends on gives item ERROR "... must be unpublished first. Dependent entry(ies): <names>" and jobState ERROR inside a 200. Maximum 199 per call. Unpublish before renaming a process or its API name, changing Run On or Applies To, or deleting it. Supersedes [L-CAI-102](../cai/L-CAI-102.md).

# Evidence

Status read-backs in two orgs, including 59 legacy assets in one cleanup (2026-09-28/29); dependent-entry error per Invoke guide p.33[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-102](../cai/L-CAI-102.md)
