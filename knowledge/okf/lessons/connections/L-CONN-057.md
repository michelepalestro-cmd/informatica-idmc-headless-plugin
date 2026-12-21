---
type: "IDMC Lesson"
title: "MySQL-protocol warehouses (for example Apache Doris) through JDBC V2"
description: "Write through a JDBC V2 connection with the MySQL JDBC driver (`mysql-connector-j`) staged in `<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common` (agent user, mode 644, checksum-identical when copied bet…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-057"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MySQL-protocol warehouses (for example Apache Doris) through JDBC V2

Write through a JDBC V2 connection with the MySQL JDBC driver (`mysql-connector-j`) staged in `<agent_home>/ext/connectors/thirdparty/informatica.jdbc_v2/common` (agent user, mode 644, checksum-identical when copied between agents), and truncate with `Pre SQL` for reloads. Without the jar on the DTM path runs fail with an 'invalid format' error. Rows written to UNIQUE KEY tables of such a warehouse are upserted by key and the writer does not truncate, so rows deleted at the source stay in the target: keep the `Pre SQL` truncate for full reloads (mind its failure mode, [L-CDI-208](../cdi/L-CDI-208.md)), and for mirror tables in a consolidated mapping add a key-sync delete branch (a Joiner with the source keys as master, outer, against the target keys, a Filter `ISNULL(<source_key>)`, then a target instance with operation Delete); never on append-history targets ([L-CDI-199](../cdi/L-CDI-199.md)). Because a JDBC V2 target writes into the database bound on its connection ([L-CDI-040](../cdi/L-CDI-040.md)), prove the branch through a scratch connection bound to a scratch database seeded with a few fake keys that must disappear.

# Evidence

Target connections green and the lane validated 12/12 and 17/17 (2026-09-17 to 2026-09-28); two fake keys seeded into three scratch tables were removed and counts matched the source on 12 tables (2026-09-29)[^evidence]

[^evidence]: Field evidence
