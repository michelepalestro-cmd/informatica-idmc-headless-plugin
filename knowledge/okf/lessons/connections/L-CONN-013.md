---
type: "IDMC Lesson"
title: "Take database credentials from the running application, and do not trust a green JDBC V2 test"
description: "A JDBC V2 connection test reported success while the stored password was wrong (JDBC V2 may not pass the password at all, L-CONN-048); a native-connector test exposed the real authentication failure."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-013"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-27"}]
stale_after: "2026-10-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Take database credentials from the running application, and do not trust a green JDBC V2 test

A JDBC V2 connection test reported success while the stored password was wrong (JDBC V2 may not pass the password at all, [L-CONN-048](../connections/L-CONN-048.md)); a native-connector test exposed the real authentication failure. Take credentials from the running application's own configuration (for example `docker exec <app> printenv DATABASE_URL`) rather than guessing.

# Evidence

Native test failed with the assumed password and passed with the runtime one (2026-06-27)[^evidence]

[^evidence]: Field evidence
