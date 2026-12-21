---
type: "IDMC Lesson"
title: "BigQuery custom-query sources need useLegacySQLForCustomQuery=false"
description: "For a BigQuery V2 connection used as a custom SQL query source, set the connection attribute `useLegacySQLForCustomQuery=false` so queries run as standard SQL, and re-supply the private key in the same update (L-CONN-00…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-041"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery custom-query sources need useLegacySQLForCustomQuery=false

For a BigQuery V2 connection used as a custom SQL query source, set the connection attribute `useLegacySQLForCustomQuery=false` so queries run as standard SQL, and re-supply the private key in the same update ([L-CONN-007](../connections/L-CONN-007.md)).

# Evidence

A custom-query task then succeeded with 33,138 rows (2026-09-23)[^evidence]

[^evidence]: Field evidence
