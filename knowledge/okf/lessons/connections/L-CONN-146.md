---
type: "IDMC Lesson"
title: "Snowflake KeyPair mode hides the connector's role field: carry role=<ROLE> in connParams.additionalparam"
description: "With `connParams.authentication = KeyPair`, the connector metadata no longer exposes `role`, so set the role as `role=<ROLE>` inside `connParams.additionalparam` (&-joined JDBC parameters such as `db=..&schema=..&role=.…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-146"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake KeyPair mode hides the connector's role field: carry role=<ROLE> in connParams.additionalparam

With `connParams.authentication = KeyPair`, the connector metadata no longer exposes `role`, so set the role as `role=<ROLE>` inside `connParams.additionalparam` (&-joined JDBC parameters such as `db=..&schema=..&role=..`). Read the current additionalparam live and append idempotently. Refuse a conflicting existing role= unless forced. The privateKeyFile path is a path on the agent host (a Windows host in that code, Linux in [L-CONN-092](../connections/L-CONN-092.md)), so match the key file's stem to the Snowflake user exactly: a substring match passes false friends such as <USER> vs DEV_<USER>.p8. [L-CONN-092](../connections/L-CONN-092.md) had `role` directly in connParams and tested green, so use additionalparam only when the metadata hides `role`, never both. Refines [L-CONN-092](../connections/L-CONN-092.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
