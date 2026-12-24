---
type: "IDMC Lesson"
title: "A placeholder in a match key ruins the fuzzy index: records without the key all look alike"
description: "Records without a business key carried `NONE|<record key>`."
tags: ["mdm", "gotcha", "586"]
x-idmc-id: "L-MDM-142"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A placeholder in a match key ruins the fuzzy index: records without the key all look alike

Records without a business key carried `NONE|<record key>`. The rule was exact, but candidates are picked by a fuzzy index, to which those texts look alike: 353 million candidate pairs for 81,586 matches, and over 18,000 records reached the comparison limit and were not fully compared. Leave a missing key empty or use short values that share no text.

# Evidence

Job counters of a 61,000-record match run (2026-12-23); the cause is likely, not proven[^evidence]

[^evidence]: Field evidence
