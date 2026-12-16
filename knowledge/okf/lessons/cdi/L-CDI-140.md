---
type: "IDMC Lesson"
title: "Cross-engine parity fingerprints: normalize, then counts and a keyset hash"
description: "Compute on both engines `COUNT(*)`, `COUNT(DISTINCT key)` and an order-independent keyset hash: `BIT_XOR(FARM_FINGERPRINT(ARRAY_TO_STRING([...], '|')))` on BigQuery, `CHECKSUM_AGG(CONVERT(bigint, HASHBYTES('SHA2_256', C…"
tags: ["cdi", "recipe", "SHA2_256"]
x-idmc-id: "L-CDI-140"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cross-engine parity fingerprints: normalize, then counts and a keyset hash

Compute on both engines `COUNT(*)`, `COUNT(DISTINCT key)` and an order-independent keyset hash: `BIT_XOR(FARM_FINGERPRINT(ARRAY_TO_STRING([...], '|')))` on BigQuery, `CHECKSUM_AGG(CONVERT(bigint, HASHBYTES('SHA2_256', CONCAT_WS('|', ...))))` on T-SQL. The engines hash and render NULL, decimals and dates differently, so normalize first: NULL → '', money to NUMERIC(18,2), dates as ISO UTC, the same TRIM, column order and delimiter.

# Evidence

dual-dialect fingerprint SQL used between two warehouses[^evidence]

[^evidence]: Field evidence
