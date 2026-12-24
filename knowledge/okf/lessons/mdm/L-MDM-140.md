---
type: "IDMC Lesson"
title: "First load with your own master key: map it to businessId and MDM groups the records without a match job"
description: "When the source data already has a master key, map it to the target field `businessId`."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-140"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# First load with your own master key: map it to businessId and MDM groups the records without a match job

When the source data already has a master key, map it to the target field `businessId`. Records that share it merge straight into one master; a new key starts a new master; a record sent again under the same source key is updated in place. This avoids the match job's limits for the first load. It also carries every error of your key into MDM, so test the key first. Never use the prefix of MDM's own id format.

# Evidence

127,220 masters from 200,000 records, as expected; 179 of 179 sampled records under the right master (2026-12-24)[^evidence]

[^evidence]: Field evidence
