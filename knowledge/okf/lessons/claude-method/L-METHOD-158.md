---
type: "IDMC Lesson"
title: "A live UI over batch IDMC steps must never wait unbounded: show each value from the earliest stage that has it, start verification on landing, and time out to an amber 'flagged for review' state that updates in place"
description: "A demo page traced sign-up -> CDC -> cleanse/match -> address verification -> DQ check and spun on 'checking...' whenever a batch job was slow, failed during a runtime outage or skipped the record."
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-158"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A live UI over batch IDMC steps must never wait unbounded: show each value from the earliest stage that has it, start verification on landing, and time out to an amber 'flagged for review' state that updates in place

A demo page traced sign-up -> CDC -> cleanse/match -> address verification -> DQ check and spun on 'checking...' whenever a batch job was slow, failed during a runtime outage or skipped the record. What worked: (1) show cleaned name/phone/email as soon as the golden record has them (about 25 s after CDC) instead of waiting for a later DQ job that ran once per 3-6 minute cycle, and add the check mark when it finishes; (2) trigger verification when the record lands instead of on the next scheduled cycle (result 8 s after CDC instead of up to 20 s more); (3) after 75 s with no result, finish the step in amber ('not verified yet, flagged') and update in place if the result arrives; dashboards use 2 minutes. Verify with an N-person burst test whose pass rule is 'every step finished, not running, within 2 minutes'. Refines [L-CDI-206](../cdi/L-CDI-206.md).

# Evidence

Page steps (CDC + cleaned values + address) finished in 33-49 s; dashboard rows ready 29-53 s; CDC 11-43 s (avg ~21 s); DQ check mark ~3 min; 21/21 checks passed after the change[^evidence]

[^evidence]: Field evidence
