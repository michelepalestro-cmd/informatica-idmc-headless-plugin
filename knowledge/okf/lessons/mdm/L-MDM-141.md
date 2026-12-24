---
type: "IDMC Lesson"
title: "A Match and Merge run can join records only two at a time and then skip them as already matched"
description: "With three or more copies of one entity, one run joined pairs and left the rest: three equal records ended as 2 + 1, and a second run skipped them as already matched."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-141"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Match and Merge run can join records only two at a time and then skip them as already matched

With three or more copies of one entity, one run joined pairs and left the rest: three equal records ended as 2 + 1, and a second run skipped them as already matched. On 951 copies of 300 entities 95.8 % of the joined pairs were right but only 35.4 % of the true pairs were found. Test with groups of three to ten copies, not with pairs, before trusting a match model.

# Evidence

Invented triples and 951 marked copies in one match model (2026-12-23); cause not found[^evidence]

[^evidence]: Field evidence
