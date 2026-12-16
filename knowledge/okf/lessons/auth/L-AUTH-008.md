---
type: "IDMC Lesson"
title: "Sweep the host family by DNS before believing a service-level 404"
description: "DNS lookups are free and need no auth."
tags: ["auth", "law", "404"]
x-idmc-id: "L-AUTH-008"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sweep the host family by DNS before believing a service-level 404

DNS lookups are free and need no auth. Resolve `<pod>-ing`, `-mdm`, `-cai`, `-dqcloud-api`, `-dqprofile`, `-apigw` and `-apim`, plus `idmc-api.<domain>` and `cdgc-api.<domain>`, and a deliberately bogus `<pod>-bogusZZZ` that must fail. On one `dmp-us` pod `-ing`, `-apigw`, `-apim`, `-mdm`, `-dqcloud-api`, `-dqprofile` and `-cai` resolved while `-dam`, `-prep`, `-dataprep`, `-clairegpt` and `-ai` did not. This check overturned a whole-product UI-only verdict: Database Ingestion paths 404 on the pod host because the service lives on `<pod>-ing`.

# Evidence

DNS results plus same-path A/B across hosts and bogus-twin controls (2026-07-26)[^evidence]

[^evidence]: Field evidence
