---
type: "IDMC Lesson"
title: "Switching the org's authentication type to JWT changes what the login returns; stage clients first"
description: "An org administrator can set the org's authentication type to JWT (recorded as Administrator > Authentication > Authentication Type in June 2026 and as Administrator > Settings > General settings > Authentication type i…"
tags: ["auth", "recipe"]
x-idmc-id: "L-AUTH-032"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-03"}]
stale_after: "2027-01-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Switching the org's authentication type to JWT changes what the login returns; stage clients first

An org administrator can set the org's authentication type to JWT (recorded as Administrator > Authentication > Authentication Type in June 2026 and as Administrator > Settings > General settings > Authentication type in a September plan). With it on, the v3 login `userInfo.sessionId` was a JWT (it starts with `ey`, about 1,700 characters) that CDGC GETs accepted as Bearer. A vendor thread said managed MCP needs the org on JWT, and the plan expected session-ID clients (`INFA-SESSION-ID`, `icSessionId`) to break after the switch; neither claim was verified, and later MCP calls succeeded with OAuth-client tokens and identity JWTs without the org's mode being recorded. Before flipping, move clients behind an `AUTH_MODE=session|jwt` flag, pause schedulers, and keep the switch reversible.

# Evidence

The login sessionId began with ey and was accepted as Bearer (2026-06-27); switch plan only (2026-09-03)[^evidence]

[^evidence]: Field evidence
