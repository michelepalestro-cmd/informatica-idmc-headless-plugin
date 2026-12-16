---
type: "IDMC Lesson"
title: "Flex Gateway Local Mode: it needs a Local Mode registration.yaml, a Connected Mode copy pulls another environment's APIs, and rate limiting is the proven local policy"
description: "A Flex Gateway in Local Mode needs a registration.yaml in its conf.d even though it reads its APIs from local files; without one it loads '0 listeners' and never binds its port."
tags: ["environment-ops", "gotcha", "429"]
x-idmc-id: "L-ENV-090"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-11"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Flex Gateway Local Mode: it needs a Local Mode registration.yaml, a Connected Mode copy pulls another environment's APIs, and rate limiting is the proven local policy

A Flex Gateway in Local Mode needs a registration.yaml in its conf.d even though it reads its APIs from local files; without one it loads '0 listeners' and never binds its port. Do not copy a registration.yaml from a gateway that runs in Connected Mode: that file points the gateway at the control plane, so the new gateway connects, ignores its local API files and serves the other environment's routes (the other stack's paths answer 200, its own paths 404). Keep a backup of a Local Mode registration and reuse it: `flexctl registration create` needs `--mode local|connected|disconnected` plus platform credentials (a token, a user or a connected app), so a registration cannot be minted offline. Local API file pattern: a route matching '/<prefix>(/.*)' to a Service upstream, with destinationPath '' to strip the prefix before forwarding. The rate-limiting-flex policy works in Local Mode and returns 429 with `x-ratelimit-limit` and `x-ratelimit-remaining` headers; prove client-id enforcement separately before relying on it ([L-ENV-068](../environment-ops/L-ENV-068.md)). A useful pattern is a gateway pair in front of the same upstream: an external one that is rate-limited and firewall-scoped and an internal one bound to loopback with no throttle for service-to-service calls. Local Mode removes any runtime dependency on the platform account (no exposure to lockout or trial expiry), but the vendor console then shows the APIs as inactive ([L-ENV-068](../environment-ops/L-ENV-068.md)).

# Evidence

Copying a Connected Mode registration made a second gateway serve the first stack's routes (/<first-prefix> 200, /<own-prefix> 404); with the Local Mode registration it served only its own API file; without any registration it bound no listener; a 200-request burst against a 120-per-60 s limit gave 120 x 200 plus 80 x 429 with the rate-limit headers[^evidence]

[^evidence]: Field evidence
