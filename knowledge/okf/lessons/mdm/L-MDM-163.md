---
type: "IDMC Lesson"
title: "Match keys that pass on invented records can split one real entity in four: test them on real source records before the load"
description: "Keys built and proven on invented duplicates joined 2,907 of 2,907 cases, then split 25 % of real entities."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-163"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Match keys that pass on invented records can split one real entity in four: test them on real source records before the load

Keys built and proven on invented duplicates joined 2,907 of 2,907 cases, then split 25 % of real entities. Five causes, all fixed in the mapping before MDM: (1) the record's type was used as its unit when no unit was given, and sources disagree on type; only a unit, a building or an 'unknown unit' may keep records apart; (2) a unit pattern without a word boundary read NORTHWEST as unit RTHWEST; (3) one source puts the region code in front of the number; (4) two numbering systems for one entity at one address: learn number B = number A where they meet and translate it for every record, unless B points to two entities; (5) street ending missing, spelled out, or followed by a direction. Predict the result on files first: union the records that share a key, and count entities split and entities joined wrongly, before any load.

# Evidence

File test on 51,000 random real entities, 218,526 records with a key: whole entities 38,042 -> 44,885 of 50,939; wrong joins 4 -> 1 (2026-12-25)[^evidence]

[^evidence]: Field evidence
