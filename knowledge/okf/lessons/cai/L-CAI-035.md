---
type: "IDMC Lesson"
title: "Send inputs as strings; unknown fields return 400 'extra'; nested webhooks need a bridge"
description: "The field callers sent every input value as a JSON string; a process with no inputs accepts `{}`, and an unknown property returns 400 \"extra\"."
tags: ["cai", "gotcha", "400"]
x-idmc-id: "L-CAI-035"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Send inputs as strings; unknown fields return 400 'extra'; nested webhooks need a bridge

The field callers sent every input value as a JSON string; a process with no inputs accepts `{}`, and an unknown property returns 400 "extra". A flat input schema rejects a provider's raw webhook (nested payload plus a signature header) with 400: either author the process to accept and verify the provider payload, or run a bridge that pulls authenticated events from the provider API, flattens them and invokes the process.

# Evidence

raw webhook 400 and bridge calls 200 (2026-07-08); 400 'extra' on an unknown field (2026-07-09)[^evidence]

[^evidence]: Field evidence
