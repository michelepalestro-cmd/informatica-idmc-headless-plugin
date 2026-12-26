---
type: "IDMC Lesson"
title: "Relationship records go in one by one, about 3 a second"
description: "POST business-entity/public/api/v1/relationship/<relationshipId> with 12 threads: 299 links in 86 s."
tags: ["mdm", "perf"]
x-idmc-id: "L-MDM-159"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Relationship records go in one by one, about 3 a second

POST business-entity/public/api/v1/relationship/<relationshipId> with 12 threads: 299 links in 86 s. Sending the same pair again returns the same id. The Business 360 FEP connector failed to read a relationship whose two ends are the same business entity (entry already exists in the collection). For millions of links keep the parent id as a field and load that in bulk.

# Evidence

2026-12-25[^evidence]

[^evidence]: Field evidence
