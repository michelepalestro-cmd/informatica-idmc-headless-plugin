---
type: "IDMC Lesson"
title: "Put the DQ agent next to the data: a cross-cloud agent means opening the production database and paying egress on every full-table run"
description: "The only healthy agent ran in a different cloud from a very large ClickHouse table."
tags: ["connections", "decision"]
x-idmc-id: "L-CONN-134"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Put the DQ agent next to the data: a cross-cloud agent means opening the production database and paying egress on every full-table run

The only healthy agent ran in a different cloud from a very large ClickHouse table. Reaching it would have meant opening the production database to the other cloud and moving the full table out on every DQ run, and the hosted agent was no alternative (no profiling engine, no custom JDBC driver, public exposure). Choose the agent location by where the data is: either an agent inside the data's network under strict caps, or profile a sample copy in a database the existing agent already reaches and apply the accepted rules in the warehouse.

# Evidence

Agent in cloud A blocked on both public and private addresses of the database in cloud B; about 100M rows / over 15 GiB compressed per run would have left the cloud; database logins accepted only internal networks (2026-10-29)[^evidence]

[^evidence]: Field evidence
