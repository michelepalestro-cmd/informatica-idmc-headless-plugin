---
type: "IDMC Lesson"
title: "Session-ID REST authentication is deprecated: JWT becomes the default after the October 2026 release, JWT values are capped at 2,000 characters, and some clients must not use it (documented)"
description: "The Data Integration What's New notices of April and July 2026 say that session-based REST authentication has been deprecated since the October 2025 release and will be dropped in a future release, and that session-base…"
tags: ["auth", "law", "401"]
x-idmc-id: "L-AUTH-033"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Session-ID REST authentication is deprecated: JWT becomes the default after the October 2026 release, JWT values are capped at 2,000 characters, and some clients must not use it (documented)

The Data Integration What's New notices of April and July 2026 say that session-based REST authentication has been deprecated since the October 2025 release and will be dropped in a future release, and that session-based stays the default until JWT becomes the default 'sometime after the October 2026 release' (the April notice had said October 2026, so the date has slipped once). The org administrator chooses the REST authentication type in Administrator settings ([L-AUTH-032](../auth/L-AUTH-032.md)). With JWT on, the browser UI switches by itself and REST calls still send the session header, but its value is a JWT with a fixed expiry set in Administrator, so scripts must re-authenticate on a timer and on a 401 instead of relying on a long-lived session. From the October 2026 release JWT values are limited to 2,000 characters and longer ones are truncated: a JWT session value of about 1,700 characters was observed ([L-AUTH-032](../auth/L-AUTH-032.md)), so check token length in clients that add claims or wrap tokens. Do not enable JWT authentication where API Manager or the REST V2 Connector calls IDMC APIs; API Center and, since April 2026, B2B Gateway support it. A related credential change in the same notices: source-control access to Bitbucket needs a Bitbucket API token, because app passwords stopped working on 2026-06-09. Design every script for both modes now: auth behind a session|jwt switch, refresh on a timer and on 401.

# Evidence

Vendor What's New important notices of April 2026 and July 2026 (including the July 'Upcoming change' on the 2,000-character limit), read 2026-10-02; a ~1,700-character JWT session value observed live (2026-06-27); an org switched to JWT by default not yet observed[^evidence]

[^evidence]: Field evidence
