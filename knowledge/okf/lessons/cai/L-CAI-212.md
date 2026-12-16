---
type: "IDMC Lesson"
title: "Wrap a Marketplace write in a CAI process: POST <pod>-cai/active-bpel/rt/<process> with a form field payload={items:[...]}"
description: "One integration creates, updates and deletes Marketplace data assets through tenant-deployed CAI processes (e.g."
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-212"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Wrap a Marketplace write in a CAI process: POST <pod>-cai/active-bpel/rt/<process> with a form field payload={items:[...]}

One integration creates, updates and deletes Marketplace data assets through tenant-deployed CAI processes (e.g. `/active-bpel/rt/Marketplace_Create_DataAssets`) on the `<pod>-cai.<domain>.informaticacloud.com` host instead of calling the Marketplace API directly. The call is `Content-Type: application/x-www-form-urlencoded` with a single field `payload=<URL-encoded JSON {"items":[{name, refId, description, source, type, technicalAssetName, status, ...}]}>`, headers INFA-SESSION-ID, X-INFA-ORG-ID and Bearer JWT; the reply may be wrapped in an `output` field. The process names are the tenant's own, not vendor endpoints; direct `POST .../marketplace/api/v1/dataAssets` also works.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
