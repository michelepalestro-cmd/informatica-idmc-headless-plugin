---
type: "IDMC Lesson"
title: "API-gateway usage into the warehouse: the gateway's own log output lands in seconds, gateway expressions have no clock, and the integration split decides the route"
description: "A self-managed MuleSoft Flex Gateway (1.13.x, also in Local Mode) embeds Fluent Bit: a `Configuration` resource with `spec.logging.outputs` (a BigQuery output) plus `accessLogs` on every gateway streams access logs into…"
tags: ["environment-ops", "pattern", "440"]
x-idmc-id: "L-ENV-088"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# API-gateway usage into the warehouse: the gateway's own log output lands in seconds, gateway expressions have no clock, and the integration split decides the route

A self-managed MuleSoft Flex Gateway (1.13.x, also in Local Mode) embeds Fluent Bit: a `Configuration` resource with `spec.logging.outputs` (a BigQuery output) plus `accessLogs` on every gateway streams access logs into a warehouse table in about 3-5 s, and message-logging policy lines tagged as access logs route there too; a policy rejection (a call without a client id) was visible in the warehouse within about 1 s and on a dashboard tile within about 25 s. Use a service account that can only write that dataset, mount its key read-only, partition the raw table by ingest day with an expiry (14 days), set `retry_limit no_limits` and `storage.total_limit_size` on the output, use `ingested_at DEFAULT CURRENT_TIMESTAMP()` with streaming inserts, and build the reporting tables as views over the log table plus any frozen history table. Gateway policy expressions have no clock (`now()` is a parse error and `uuid()` is evaluated once), so the gateway cannot time calls: add a `server-timing: app;dur=<ms>` response header in each backend and log it as a field. Give policies an explicit order (credential policies otherwise mask tier rate limits), report p50 only with at least 5 timed calls and p95 with at least 20 ([L-METHOD-049](../claude-method/L-METHOD-049.md)), and do not recreate a gateway shortly before a demo. Neither this stream nor a CAI process costs IDMC jobs, while a 4-task IDMC landing lane every 5 minutes costs about 1,440 jobs a day ([L-IPU-042](../ipu-licensing/L-IPU-042.md)). Where the integration split sends analytics ingestion through IDMC ([L-CAI-088](../cai/L-CAI-088.md)), carry the same events through a CAI process instead of the gateway's own output, so the feed keeps IDMC lineage.

# Evidence

Gateway access logs landing in 3-5 s; a rejected-call probe raised the tile count by 1 within about 25 s; per-call latency from the header live on all backends; an interpolated '1,600 ms' p95 traced to 13 timed calls; a replaced 5-minute IDMC landing lane retired[^evidence]

[^evidence]: Field evidence
