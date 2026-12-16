---
type: "IDMC Lesson"
title: "JWT-authentication orgs return a JWT as the session id: allow up to 16,000 characters and re-auth before expiry"
description: "An org admin can set the org's REST authentication type to Session ID (30 minutes idle expiry plus up to a 2-minute grace) or JWT."
tags: ["auth", "fact"]
x-idmc-id: "L-AUTH-125"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JWT-authentication orgs return a JWT as the session id: allow up to 16,000 characters and re-auth before expiry

An org admin can set the org's REST authentication type to Session ID (30 minutes idle expiry plus up to a 2-minute grace) or JWT. Under JWT the 'session id' returned by v2/v3 login is a JWT, so the documented maximum session-id length is 16,000 characters; size header buffers, DB columns and log masks for that. Scripts must re-authenticate before the JWT expires rather than relying on idle refresh. The header name is still icSessionId (v2), INFA-SESSION-ID (v3) or IDS-SESSION-ID (other services). Live tests saw the v2 session die 30 minutes after grant even while busy ([L-AUTH-027](../auth/L-AUTH-027.md)), so keep refreshing at about 25 minutes whatever the docs call the expiry; and the October 2026 notices cap JWT values at 2,000 characters ([L-AUTH-033](../auth/L-AUTH-033.md)): size for the larger figure until one is observed.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
