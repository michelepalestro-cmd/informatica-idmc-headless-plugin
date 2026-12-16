---
type: "IDMC Lesson"
title: "Change a connection secret headless by re-importing the connection with OVERWRITE, then republish"
description: "In July a connection-asset REST attempt returned 403 and processes rejected the key as an input, so connection secrets were recorded as UI-only."
tags: ["cai", "overturned", "403"]
x-idmc-id: "L-CAI-061"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Change a connection secret headless by re-importing the connection with OVERWRITE, then republish

In July a connection-asset REST attempt returned 403 and processes rejected the key as an input, so connection secrets were recorded as UI-only. In September connections were rebuilt headless instead: regenerate the AI_CONNECTION XML with the new value under the same GUID, import it with OVERWRITE, republish the connection, and verify with one real call (a token request or an upsert). This route writes the value unencrypted ([L-CAI-060](../cai/L-CAI-060.md)). The documented `PUT .../active-bpel/asset/v1/update?assetType=AppConnection` is a second route, untested. Supersedes [L-CAI-103](../cai/L-CAI-103.md).

# Evidence

builder re-run after a secret rotation and after a consumer-key fix, token and upsert calls green afterwards (2026-09-25/26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-103](../cai/L-CAI-103.md)
