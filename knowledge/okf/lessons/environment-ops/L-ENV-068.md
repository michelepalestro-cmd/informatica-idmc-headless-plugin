---
type: "IDMC Lesson"
title: "API gateways in Local Mode make the vendor console show every API as inactive; demo from the gateway's own metrics"
description: "When the API gateways run in Local Mode (configuration from files, not from the vendor control plane), the vendor's API manager lists every API instance as inactive and every gateway as disconnected, and an expired tria…"
tags: ["environment-ops", "gotcha", "401"]
x-idmc-id: "L-ENV-068"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# API gateways in Local Mode make the vendor console show every API as inactive; demo from the gateway's own metrics

When the API gateways run in Local Mode (configuration from files, not from the vendor control plane), the vendor's API manager lists every API instance as inactive and every gateway as disconnected, and an expired trial subscription adds a warning banner, although the gateways serve traffic and enforce their local policies normally. Rate limiting was proven in Local Mode with 429s ([L-ENV-090](../environment-ops/L-ENV-090.md)); client-id enforcement (401 without credentials, 200 with an approved client application) was proven only on Connected Mode and cloud-hosted gateways, and one Local Mode build was reported to fall back to rate limiting, so prove it on a Local Mode gateway with a no-credential call that must return 401 before relying on it. Before a demo, read the entitlements and the subscription expiry with a read-only API call, and show the policy effects from the gateway's own logs or metrics (calls, blocked calls, latency per API) instead of the vendor console.

# Evidence

A read-only account, API Manager and gateway listing through the vendor platform API; client-id enforcement 401 -> 200 proven on Connected Mode and cloud-hosted gateways only (2026-08-17 to 2026-08-20)[^evidence]

[^evidence]: Field evidence
