---
type: "IDMC Lesson"
title: "A list entry without its own key is added again on every write"
description: "Adding an entry to a field group (a repeating list) twice keeps both, even with identical values."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-161"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A list entry without its own key is added again on every write

Adding an entry to a field group (a repeating list) twice keeps both, even with identical values. Send your own fixed key as the entry's _id (REST) or as the list row's source primary key (bulk): the entry is then updated, also when another source sends it. Build the key in the mapping and reuse the key MDM already holds.

# Evidence

26 of 26 test records right after three writes from two sources; without a key every copy stayed (2026-12-25)[^evidence]

[^evidence]: Field evidence
