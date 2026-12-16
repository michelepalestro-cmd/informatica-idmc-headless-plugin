---
type: "IDMC Lesson"
title: "REST service-connector errors: failOnError false returns the status as data, true raises a fault HTTP_<n>"
description: "With `failOnError=\"false\"` on an action, the HTTP status lands in an output field marked `responseStatusCode=\"true\"` and the JSON properties of the error body are still mapped, with no fault; a transport or URL error co…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-129"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REST service-connector errors: failOnError false returns the status as data, true raises a fault HTTP_<n>

With `failOnError="false"` on an action, the HTTP status lands in an output field marked `responseStatusCode="true"` and the JSON properties of the error body are still mapped, with no fault; a transport or URL error comes back as status 500. With `failOnError="true"` the step faults with the code `HTTP_<n>` and the response body as the reason, which an eventContainer (catch) around the Service step catches. Use false when the process decides by status (retry on 5xx, park or reject on 4xx).

# Evidence

a 422 returned as data, a 422 raised as HTTP_422 and caught, a dead URL returned as 500 (2026-10-08)[^evidence]

[^evidence]: Field evidence
