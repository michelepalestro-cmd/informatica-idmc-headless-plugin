---
type: "IDMC Lesson"
title: "Unprefixed or reversed host forms have no DNS, and -apigw/-apim 503s carry no meaning"
description: "Service hosts are always `<pod>-<service>.<domain>`: `mdm.<domain>`, `apigw-pod.<domain>`, `<pod>-cdgc`, `<pod>-mdm-model`, `<pod>-b360` and `<pod>-cs` do not resolve."
tags: ["auth", "gotcha", "503"]
x-idmc-id: "L-AUTH-009"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Unprefixed or reversed host forms have no DNS, and -apigw/-apim 503s carry no meaning

Service hosts are always `<pod>-<service>.<domain>`: `mdm.<domain>`, `apigw-pod.<domain>`, `<pod>-cdgc`, `<pod>-mdm-model`, `<pod>-b360` and `<pod>-cs` do not resolve. `<pod>-apigw` and `<pod>-apim` answer nginx 503 on every path, bogus ones included: a load balancer with no backend, so a 503 there proves neither presence nor absence of a route.

# Evidence

DNS failures; identical 503 on real and bogus paths (2026-07-26)[^evidence]

[^evidence]: Field evidence
