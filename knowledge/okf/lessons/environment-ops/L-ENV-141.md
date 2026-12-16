---
type: "IDMC Lesson"
title: "Webhook URLs are credentials: httpx logs full request URLs at INFO"
description: "httpx logs every request's full URL at INFO, and for a Slack incoming webhook the URL is the credential."
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-141"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Webhook URLs are credentials: httpx logs full request URLs at INFO

httpx logs every request's full URL at INFO, and for a Slack incoming webhook the URL is the credential. On a shared host whose journald the team group can read, that leaks the webhook. Raise the httpx/httpcore loggers to WARNING, and never log the URL in your own post-failure messages (log the exception type only).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
