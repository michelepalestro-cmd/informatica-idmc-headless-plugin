---
type: "IDMC Lesson"
title: "Inside one source system the source id is the identity: veto pairs with two ids from that source, and require same-record evidence even when the ids are equal"
description: "Matching on address inside one source system mostly paired distinct entities: 147 of 157 sampled clusters were different records that happened to share or resemble an address, and about 90 % of same-id, same-address pai…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-122"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Inside one source system the source id is the identity: veto pairs with two ids from that source, and require same-record evidence even when the ids are equal

Matching on address inside one source system mostly paired distinct entities: 147 of 157 sampled clusters were different records that happened to share or resemble an address, and about 90 % of same-id, same-address pairs were separate units with their own values. Treat two different ids from one source as two entities (a hard veto) and keep probabilistic or fuzzy linkage for pairs across sources. When two rows share an id, merge only with same-record evidence: the whole group carries exactly one distinct value of a fingerprint attribute (one group of 61 rows with 31 distinct values had been merged wrongly), or equal year plus size within 5 %. Compare ids by their raw bytes and keep the scoping key (region + sub-region + exact id): stripping internal spaces merged distinct fixed-width ids, and ids that only match after trim, upper-casing or control-character removal were differently encoded records. Treat groups above about 20 rows as bad keys or containers, not duplicates.

# Evidence

a production mastering build, 2026-10: two rule versions over a national entity graph, judged samples per rule[^evidence]

[^evidence]: Field evidence
