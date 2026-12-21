---
type: "IDMC Lesson"
title: "Login volume alone was blamed for one lock: reuse one cached session everywhere"
description: "Cache the session with its grant time and share it across every script and browser run instead of logging in per call or per script."
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-040"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Login volume alone was blamed for one lock: reuse one cached session everywhere

Cache the session with its grant time and share it across every script and browser run instead of logging in per call or per script. One lock was attributed to login volume rather than to a bad password: every enumeration and probe script opened fresh v3 and v2 sessions, a 696-object inventory completed, and the lock tripped mid-session. Keep browser automation serial.

# Evidence

Lock mid-session after a 696-object inventory (2026-08-20)[^evidence]

[^evidence]: Field evidence
