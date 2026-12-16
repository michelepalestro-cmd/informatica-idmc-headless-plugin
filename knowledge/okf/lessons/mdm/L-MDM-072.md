---
type: "IDMC Lesson"
title: "A surname + street-number match key merges different people at one address; add the first initial and keep every copy of the rule identical"
description: "A deterministic person key of lower(surname)|house-number collapses two people of one household (same surname, same street number) into one golden record, so a new sign-up 'disappears' from every dashboard."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-072"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A surname + street-number match key merges different people at one address; add the first initial and keep every copy of the rule identical

A deterministic person key of lower(surname)|house-number collapses two people of one household (same surname, same street number) into one golden record, so a new sign-up 'disappears' from every dashboard. Use surname|first-initial|house-number, and surname|first-initial|email when the address has no number. The key usually exists in more than one place (the batch mapping that builds the golden table AND any real-time view that dedupes the change stream); change all of them together and tie out counts before and after (raw sign-ups, curated, customers without tests), or the batch and real-time layers disagree by exactly the wrongly merged people.

# Evidence

before: household of 2 merged, customers 715; after: 2 separate keys, customers 716; batch and real-time layers equal again[^evidence]

[^evidence]: Field evidence
