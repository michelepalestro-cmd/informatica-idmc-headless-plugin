---
type: "IDMC Lesson"
title: "Send the three identity headers; Bearer alone gets 401 on writes"
description: "On `idmc-api.<domain>`, `cdgc-api.<domain>` and `<pod>-mdm.<domain>` send `Authorization: Bearer <jwt>`, `IDS-SESSION-ID: <sid>` and `X-INFA-ORG-ID: <orgIdV3>`."
tags: ["auth", "gotcha", "401", "500"]
x-idmc-id: "L-AUTH-024"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Send the three identity headers; Bearer alone gets 401 on writes

On `idmc-api.<domain>`, `cdgc-api.<domain>` and `<pod>-mdm.<domain>` send `Authorization: Bearer <jwt>`, `IDS-SESSION-ID: <sid>` and `X-INFA-ORG-ID: <orgIdV3>`. Bearer alone gets 401 on writes (GETs tolerated it); a catalog scan with a missing header or an empty `capabilityNames` list gets 500 `Login sessionID is missing` from the ccgf-auth-pep guard. A generic helper that sent only the v3 session header got 401 on `data360` where the JWT path succeeded.

# Evidence

Bearer-only writes 401; scan 201 with all three headers; 401 vs 201 between two helpers (2026-06-28 to 2026-07-26)[^evidence]

[^evidence]: Field evidence
