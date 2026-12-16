---
type: "IDMC Lesson"
title: "Other CAI limits: rate window, 5 MB, 3,600 s, retention"
description: "REST and SOAP calls return 429 once the rate limit of the time window is exceeded."
tags: ["cai", "law", "429"]
x-idmc-id: "L-CAI-051"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Other CAI limits: rate window, 5 MB, 3,600 s, retention

REST and SOAP calls return 429 once the rate limit of the time window is exceeded. The Cloud Server accepts payloads and attachments up to 5,242,880 bytes (5 MB). A non-persistent process that runs longer than 3,600 s is terminated. With automated maintenance, completed instances stay 24 h and faulted ones 72 h in the Process Server database, and logs 30 days. Publish and unpublish accept at most 199 assets per call. Newer evidence: [L-CAI-162](../cai/L-CAI-162.md).

# Evidence

documented: Invoke guide pp.12, 25-26, 30; Design guide (attachment size) [doc][^evidence]

[^evidence]: Field evidence
