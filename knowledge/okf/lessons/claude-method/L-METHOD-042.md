---
type: "IDMC Lesson"
title: "Monitors emit an explicit unavailable or UNKNOWN with a reason, never a green zero"
description: "A collector whose source is absent or not yet deployed should detect that (for example a 404 from the native runtime) and emit `available=0` or `is_materialized=false` with a reason label, using the schema of the future…"
tags: ["claude-method", "law", "404"]
x-idmc-id: "L-METHOD-042"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Monitors emit an explicit unavailable or UNKNOWN with a reason, never a green zero

A collector whose source is absent or not yet deployed should detect that (for example a 404 from the native runtime) and emit `available=0` or `is_materialized=false` with a reason label, using the schema of the future native feed so it switches over automatically. An audit that cannot reach a system (missing client library, auth failure, network) records UNKNOWN, not NO: one missing library painted a whole column red. Never let a panel fall back to hard-coded green values when its source disappears, treat no-data as alerting, and confirm an "empty" reading with an independent query through a different client, because the monitor itself can be broken.

# Evidence

A dropped scorecard table regressed a panel to a hard-coded 18/18 green (live value 9/15); a column went 0/6 to 5/6 once the audit ran under the right interpreter[^evidence]

[^evidence]: Field evidence
