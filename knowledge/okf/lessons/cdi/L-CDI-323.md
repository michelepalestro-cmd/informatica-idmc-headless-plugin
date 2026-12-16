---
type: "IDMC Lesson"
title: "Job callbackURL: at-least-once delivery, 30 s timeout, retries for 30 minutes; make the receiver idempotent"
description: "With `callbackURL` in `POST <serverUrl>/api/v2/job`, IDMC POSTs JSON {\"@type\":\"callbackUrlResponse\", objectId, objectName, runId, endTime, status COMPLETED|FAILED} when the job ends."
tags: ["cdi", "gotcha", "HTTP 200"]
x-idmc-id: "L-CDI-323"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Job callbackURL: at-least-once delivery, 30 s timeout, retries for 30 minutes; make the receiver idempotent

With `callbackURL` in `POST <serverUrl>/api/v2/job`, IDMC POSTs JSON {"@type":"callbackUrlResponse", objectId, objectName, runId, endTime, status COMPLETED|FAILED} when the job ends. The receiver must answer HTTP 200 within 30 seconds; any other status, a timeout, downtime or a network blip counts as a failure: three immediate retries, then exponential backoff from about 30 s up to 3-minute gaps until 30 minutes have passed. So the same completion can arrive several times: dedupe on (objectId, runId). The URL must be publicly reachable from the IDMC pod, so put it behind your own authenticated gateway rather than exposing an internal service. Refines [L-CDI-308](../cdi/L-CDI-308.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
