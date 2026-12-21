---
type: "IDMC Lesson"
title: "Call CAI from an application fail-open and record every decision"
description: "Call the runtime with a short timeout (about 6 s), send every input as a string, and fail open: a CAI outage must never block a sign-up or a payment and is recorded as `ok=false`."
tags: ["cai", "process", "500"]
x-idmc-id: "L-CAI-082"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Call CAI from an application fail-open and record every decision

Call the runtime with a short timeout (about 6 s), send every input as a string, and fail open: a CAI outage must never block a sign-up or a payment and is recorded as `ok=false`. Write one row per call (process, subject, decision, ok, latency_ms, error, request, response) into an application table that the batch pipeline lands, so the decisions show up in analytics, and expose a health endpoint that makes one side-effect-free call. Run the push that creates a parent SaaS record (for example the CRM contact that later child upserts reference by external id) in a background thread and retry only transient failures there (HTTP 5xx and transport errors such as timeouts and connection resets) with a short backoff (2 s, 5 s, 10 s), persisting only the final outcome with the attempt count: a missing parent makes every later child upsert fail with 'Foreign key external ID not found' ([L-CAI-063](../cai/L-CAI-063.md)), so the parent is the one call worth retrying, and child upserts get no retry. The stored latency is then the last attempt's round trip, not the user's wait, so measure end to end separately. Before reading a daily CAI 500 rate as runtime flakiness, group the failures by the downstream error in the response body: a full target (STORAGE_LIMIT_EXCEEDED, [L-CAI-080](../cai/L-CAI-080.md)) or a same-second double call for one record ([L-CAI-079](../cai/L-CAI-079.md)) is not fixed by retries.

# Evidence

inline decision latency about 350-730 ms on the Cloud Server; hundreds of decisions recorded (2026-09-24 to 2026-09-27); per-call rows over 24 h windows: bursts of 500s on the upsert process traced to the CRM rejecting inserts (21 of 24 calls in one day failed, each after all 4 attempts) (2026-10-01)[^evidence]

[^evidence]: Field evidence
