---
type: "IDMC Lesson"
title: "Quota breaker: pause lanes on the job-cap error, one probe, one alert per day"
description: "After each run, look for \"monthly limit\" in the run or task errors."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-132"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Quota breaker: pause lanes on the job-cap error, one probe, one alert per day

After each run, look for "monthly limit" in the run or task errors. If found: - pause the automatic lanes for a backoff (60 min), recording SKIPPED entries instead of failures; - after the backoff, let exactly one lane through as a probe: the same error pauses again, a success clears the pause; - send one alert per 24 h; - expose the blocked-until time on the health endpoint; - leave manual starts and relays that are not IDMC jobs ungated; - re-derive the pause from the run log after a restart.

# Evidence

the breaker un-paused by itself when the cap was lifted; 0 new alert mails across later events[^evidence]

[^evidence]: Field evidence
