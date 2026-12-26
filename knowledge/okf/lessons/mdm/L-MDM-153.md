---
type: "IDMC Lesson"
title: "An MDM check refuses every record when its input types do not match"
description: "'Element should be of type [String]' on every POST means a check's input types are wrong, not the record."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-153"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An MDM check refuses every record when its input types do not match

'Element should be of type [String]' on every POST means a check's input types are wrong, not the record. In the rule specification declare number inputs as decimal. In the enrichment provider use numeric when all inputs are numbers, and text for all inputs when numbers and text are mixed. After a change, servers keep the old check for a few minutes: repeat a clean record many times before judging.

# Evidence

mixed inputs numeric: 400; all text: 201; 20 of 20 planted faults then caught (2026-12-24)[^evidence]

[^evidence]: Field evidence
