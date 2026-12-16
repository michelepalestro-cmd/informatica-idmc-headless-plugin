---
type: "IDMC Lesson"
title: "Give an IDMC DQ connection a scoped database login: read the source layer, write only a results database, and inherit the shared query limits"
description: "For a DQ lane on a production warehouse, create a dedicated login that can read only the layer being scored and write only a separate results database, held to the same per-query memory and thread limits as other shared…"
tags: ["connections", "security"]
x-idmc-id: "L-CONN-135"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Give an IDMC DQ connection a scoped database login: read the source layer, write only a results database, and inherit the shared query limits

For a DQ lane on a production warehouse, create a dedicated login that can read only the layer being scored and write only a separate results database, held to the same per-query memory and thread limits as other shared users, and split it into two connections (read, write). Test it from the agent host the way the agent connects, with the password in a file rather than on the command line, and confirm a wrong password is rejected. The results database then holds append-only scorecards that can be compared run to run. Refines [L-CONN-012](../connections/L-CONN-012.md).

# Evidence

Login read every row of the source table and a wrong password was rejected; limits 4 GB / 2 threads; separate read and write connections (2026-10-29)[^evidence]

[^evidence]: Field evidence
