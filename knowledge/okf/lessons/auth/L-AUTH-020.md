---
type: "IDMC Lesson"
title: "One session value worked on both v2 and v3; the header name is what is plane-specific"
description: "In September 2026 the v2 `icSessionId` was accepted on `/public/core/v3/*` as `INFA-SESSION-ID`, and the v3 `userInfo.sessionId` was accepted on `/api/v2/*` as `icSessionId`, on pods under both domain labels; wrappers r…"
tags: ["auth", "overturned"]
x-idmc-id: "L-AUTH-020"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One session value worked on both v2 and v3; the header name is what is plane-specific

In September 2026 the v2 `icSessionId` was accepted on `/public/core/v3/*` as `INFA-SESSION-ID`, and the v3 `userInfo.sessionId` was accepted on `/api/v2/*` as `icSessionId`, on pods under both domain labels; wrappers ran every v2 and v3 call on a single v2 login. The July rule "a v3 token on a v2 endpoint gives a 200 HTML page or a 404" was observed on an org where JWT-on-login made the v3 sessionId a JWT, which is probably what v2 rejected (inference; not re-tested). Keep the header name per plane; the opaque session value can be shared.

# Evidence

v2 calls 200 with the v3 sessionId (2026-09-21); all wrapper calls on one v2 login (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-078](../auth/L-AUTH-078.md)
