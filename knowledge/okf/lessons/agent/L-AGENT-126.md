---
type: "IDMC Lesson"
title: "agent.do accepts the REST session as the USER_SESSION cookie with a self-generated double-submit XSRF_TOKEN"
description: "The legacy form `https://<pod>.<domain>.informaticacloud.com/runtime/app/agent.do` can be driven with no browser login: send cookie `USER_SESSION=<v3 or v2 REST sessionId>` plus cookie `XSRF_TOKEN=<random token>`; the p…"
tags: ["agent", "pattern", "HTTP 200"]
x-idmc-id: "L-AGENT-126"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# agent.do accepts the REST session as the USER_SESSION cookie with a self-generated double-submit XSRF_TOKEN

The legacy form `https://<pod>.<domain>.informaticacloud.com/runtime/app/agent.do` can be driven with no browser login: send cookie `USER_SESSION=<v3 or v2 REST sessionId>` plus cookie `XSRF_TOKEN=<random token>`; the page renders a `csrfToken` field only when an XSRF_TOKEN cookie is sent, and the POST must carry `csrfToken` equal to that cookie (double-submit, so a random value works). GET `?actionMethod=displayUpdate&id=<agentId>` (Accept text/html), keep the `JSESSIONID` it sets for the POST, and POST with `Origin: https://<pod host>`. The response is always HTTP 200 HTML: a page without the `agentForm` element means the session was refused (log in again once); `var hasErrors = "true"` plus the text of `#InfErrorDiv` carry validation errors (an invalid value saves nothing). Refines [L-AGENT-088](../agent/L-AGENT-088.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
