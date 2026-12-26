---
type: "IDMC Lesson"
title: "MDM SaaS matching on exact rules misses every record with a blank match field, even with nullIndicator 1"
description: "A rule parcel + county + unit found 65 of 390 records: only those with a unit."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-156"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS matching on exact rules misses every record with a blank match field, even with nullIndicator 1

A rule parcel + county + unit found 65 of 390 records: only those with a unit. Fill a helper field that is never blank (NONE when there is no unit) and match on that: 390 of 390, no wrong answer. Index identifiers with indexKey Code (Console type 'Code'), not Address_Part1. Test rules first with POST {mdm}/match-ng-pair-gen/public/api/v1/searchmatch/<entity>?matchmodel=<id>&version=1, which answers in seconds, before running a match job.

# Evidence

390 made-up records, two sets, 2026-12-25; both the index type and the helper changed against the older model, only the helper between the two sets[^evidence]

[^evidence]: Field evidence
