---
type: "IDMC Lesson"
title: "The Cloud Server cannot reach private networks"
description: "A process running on the Informatica Cloud Server cannot call a service on a private network (for example an internal transcription service)."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-057"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Cloud Server cannot reach private networks

A process running on the Informatica Cloud Server cannot call a service on a private network (for example an internal transcription service). Deploy such processes to a Secure Agent process engine that has the network path, or expose the service.

# Evidence

internal service unreachable from the Cloud Server (2026-07-09)[^evidence]

[^evidence]: Field evidence
