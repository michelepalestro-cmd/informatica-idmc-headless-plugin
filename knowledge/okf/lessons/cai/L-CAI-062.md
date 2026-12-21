---
type: "IDMC Lesson"
title: "invalid_client_id on the token call means the connection's consumer key does not match the Connected App"
description: "After a rebuild, a client-credentials token request that returns `invalid_client_id` means the connection holds the wrong consumer key for the Connected App."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# invalid_client_id on the token call means the connection's consumer key does not match the Connected App

After a rebuild, a client-credentials token request that returns `invalid_client_id` means the connection holds the wrong consumer key for the Connected App. Fix the key, re-import and republish the connection, and re-test the token call before switching callers.

# Evidence

invalid_client_id until the consumer key was fixed (2026-09-26)[^evidence]

[^evidence]: Field evidence
