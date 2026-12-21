---
type: "IDMC Lesson"
title: "Two rate limits bind an agent fleet: the model API and the tracker API"
description: "The model API limit is account-wide across all subagents and the main loop (about 50 requests per minute in July 2026): hold concurrency to about 6-7 agents and fill slots as they finish, never run two fleets of the sam…"
tags: ["claude-method", "perf", "HTTP 429"]
x-idmc-id: "L-METHOD-076"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two rate limits bind an agent fleet: the model API and the tracker API

The model API limit is account-wide across all subagents and the main loop (about 50 requests per minute in July 2026): hold concurrency to about 6-7 agents and fill slots as they finish, never run two fleets of the same specialists on one key, and resume a 429-killed agent with SendMessage (its context is intact) instead of respawning it. Do mechanical tracker work (scans, label and state edits, reaping) from the main loop over plain HTTP, which does not consume the model budget. The tracker has its own throttle (HTTP 429, or `error_code 5900 RATE_LIMIT_EXCEEDED` on one self-hosted tracker): pace reads about 0.4-1.4 s apart, sleep 15-20 s on the limit error and retry, and never let a client silently truncate a paginated read.

# Evidence

Agents died on 429 with two fleets running and were stable at seven or fewer; a first board read missed about 15 issues until backoff[^evidence]

[^evidence]: Field evidence
