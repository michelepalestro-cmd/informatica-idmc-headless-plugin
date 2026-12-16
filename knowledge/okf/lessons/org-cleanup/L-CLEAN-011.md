---
type: "IDMC Lesson"
title: "Unpublish CAI assets before deleting them, in dependency order"
description: "`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/unpublish` with `Content-Type` and `Accept` both `application/vnd.api+json` and body `{\"data\":{\"type\":\"unpublish\",\"attributes\":{\"assetPaths\":[\"E…"
tags: ["org-cleanup", "route", "FRS_082"]
x-idmc-id: "L-CLEAN-011"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Unpublish CAI assets before deleting them, in dependency order

`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/unpublish` with `Content-Type` and `Accept` both `application/vnd.api+json` and body `{"data":{"type":"unpublish","attributes":{"assetPaths":["Explore/<project>/<folder>/<name>.<TYPE>.xml"]}}}` returns `data.id`; poll `/active-bpel/asset/v1/unpublish/<id>/Status` and read each item. Unpublish processes first, then app connections, then connectors (up to 199 paths per call). A published asset refuses the FRS delete with FRS_082.

# Evidence

59 legacy assets unpublished, then deleted (2026-09-28); the same order in a second org (2026-09-29)[^evidence]

[^evidence]: Field evidence
