---
type: "IDMC Lesson"
title: "Blocking on one coarse key exploded to about 208M candidate pairs; a union of tighter blocking rules is lossless when the extra field caps the score below the threshold"
description: "Blocking a 2.3M-row regional dataset on (locality, house number) alone produced about 208 million candidate pairs and the first run hit the 6 GB container cap."
tags: ["mdm", "perf"]
x-idmc-id: "L-MDM-124"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Blocking on one coarse key exploded to about 208M candidate pairs; a union of tighter blocking rules is lossless when the extra field caps the score below the threshold

Blocking a 2.3M-row regional dataset on (locality, house number) alone produced about 208 million candidate pairs and the first run hit the 6 GB container cap. Replacing it with a union of two tighter rules (same unit + equal name + compatible suffix; same unit + same suffix + same first letter) brought a full run to about 70 seconds under the cap. Adding the unit to every block lost nothing because a pair with different units can never reach the threshold; prove that with a test of the model's maximum score when that field differs, and write down the remaining blind spot (here: fuzzy names that differ in the first letter). Size the pair count before the first full run, the same way you size jobs ([L-MDM-090](../mdm/L-MDM-090.md)).

# Evidence

a production mastering build, 2026-10: region-wide dedupe in a throwaway container, 2.3M eligible rows[^evidence]

[^evidence]: Field evidence
