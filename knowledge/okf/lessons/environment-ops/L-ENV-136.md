---
type: "IDMC Lesson"
title: "A Snowflake resource monitor guards only its warehouses: a system warehouse granted to PUBLIC lets the IDMC service user spend outside the guard"
description: "The quota guard was attached to the demo warehouse only."
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-136"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Snowflake resource monitor guards only its warehouses: a system warehouse granted to PUBLIC lets the IDMC service user spend outside the guard

The quota guard was attached to the demo warehouse only. Snowflake trial accounts also have system warehouses such as `SYSTEM$STREAMLIT_NOTEBOOK_WH`, granted to PUBLIC, so the IDMC service user could use it (PUBLIC is always among a user's roles, and default secondary roles widen this) and spend credits the monitor never sees. List what the service user can use (`SHOW WAREHOUSES` as that user), then close the gap as ACCOUNTADMIN: `REVOKE USAGE ON WAREHOUSE <wh> FROM ROLE PUBLIC` (may be refused for a system warehouse) or `ALTER USER <service user> SET DEFAULT_SECONDARY_ROLES = ()`, or attach the monitor at account level. Refines [L-ENV-096](../environment-ops/L-ENV-096.md).

# Evidence

SHOW WAREHOUSES as the service user listed 3 warehouses, one outside the monitor (2026-10-13)[^evidence]

[^evidence]: Field evidence
