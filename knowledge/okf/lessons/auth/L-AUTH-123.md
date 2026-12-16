---
type: "IDMC Lesson"
title: "End a v3 REST session with POST /saas/public/core/v3/logout; the vendor connector sends the wrong header"
description: "`POST <loginHost>/saas/public/core/v3/logout` (equivalently `<baseApiUrl>/public/core/v3/logout`) with an empty body and the header `INFA-SESSION-ID: <sessionId>` ends the session."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-123"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# End a v3 REST session with POST /saas/public/core/v3/logout; the vendor connector sends the wrong header

`POST <loginHost>/saas/public/core/v3/logout` (equivalently `<baseApiUrl>/public/core/v3/logout`) with an empty body and the header `INFA-SESSION-ID: <sessionId>` ends the session. The vendor's 2018 IICS REST API service connector binds this action with an `IDS-SESSION-ID` header although its own description says INFA-SESSION-ID; a later community V3 connector inherits `INFA-SESSION-ID` from its base POST action. Use INFA-SESSION-ID, log out at the end of every CAI process that logs in, and do not reuse a session after logout.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
