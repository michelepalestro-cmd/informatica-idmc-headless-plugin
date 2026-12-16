---
type: "IDMC Lesson"
title: "Structure Discovery service: the session as cookie AND header, then X-CSRF-TOKEN on every POST, or a 404"
description: "The ISD service accepts the platform session only as both cookie `USER_SESSION` and header `IDS-SESSION-ID`: the cookie alone returns 200 `{\"valid\": false}` (a refusal dressed as success) and no session returns a 302 to…"
tags: ["cdi", "gotcha", "504"]
x-idmc-id: "L-CDI-224"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Structure Discovery service: the session as cookie AND header, then X-CSRF-TOKEN on every POST, or a 404

The ISD service accepts the platform session only as both cookie `USER_SESSION` and header `IDS-SESSION-ID`: the cookie alone returns 200 `{"valid": false}` (a refusal dressed as success) and no session returns a 302 to the login page. After validateWidget, every POST must carry `X-CSRF-TOKEN` equal to the `XSRF-TOKEN` cookie the service set; without it, or with `X-XSRF-TOKEN` instead, Tomcat answers 404, not 403, which reads like a wrong path. GETs need no CSRF header. The unauthenticated 302 points at a plain http:// URL; a client that follows it through a corporate proxy reports a 504 after about 45 s, so probe without following redirects.

# Evidence

controlled test: no CSRF header 404, X-XSRF-TOKEN 404, X-CSRF-TOKEN 200; cookie-only validateWidget 200 valid:false[^evidence]

[^evidence]: Field evidence
