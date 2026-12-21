---
type: "IDMC Lesson"
title: "ClickHouse through JDBC V2, unsigned integer targets: UInt16 from an integer port, UInt32 from a bigint port, UInt64 from decimal(20,0)"
description: "Adds UInt32 to L-CDI-264."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-291"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse through JDBC V2, unsigned integer targets: UInt16 from an integer port, UInt32 from a bigint port, UInt64 from decimal(20,0)

Adds UInt32 to [L-CDI-264](../cdi/L-CDI-264.md). Writing a ClickHouse UInt32 column from an integer (INT32) port failed with an Integer-to-Long cast error; a bigint port works. Together with [L-CDI-264](../cdi/L-CDI-264.md) the rule is: UInt16 <- integer, UInt32 <- bigint, UInt64 <- decimal(20,0), Float32 <- double, DateTime read as text. The driver expects the next wider Java type for each unsigned type (Integer, Long, BigDecimal), and the cast error names the type it wanted. Other JDBC drivers map unsigned types differently: read the cast message and give the port that Java type. Keep the full table in the mapping generator's type map so new mappings do not rediscover it. Refines [L-CDI-264](../cdi/L-CDI-264.md).

# Evidence

UInt32 dictionary columns (ordinal and order numbers) written from bigint ports in a generated mapping after the integer port failed (2026-11-02)[^evidence]

[^evidence]: Field evidence
