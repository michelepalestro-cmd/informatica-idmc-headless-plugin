---
type: "IDMC Lesson"
title: "ipd:setProcessTitle returns a boolean, is capped near 255 characters and costs a DB write"
description: "Set a searchable instance title with `ipd:setProcessTitle(substring(string-join(($temp.title, 'status:FAULTED', $err), ' '), 1, 255))` in an Assignment."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-180"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ipd:setProcessTitle returns a boolean, is capped near 255 characters and costs a DB write

Set a searchable instance title with `ipd:setProcessTitle(substring(string-join(($temp.title, 'status:FAULTED', $err), ' '), 1, 255))` in an Assignment. The function returns true or false, not the title, so assign it to a scratch temp field (for example `tmp_script_out`) and keep the title in its own temp field. Trim to 255 characters because the limit is about 256 bytes. Each update is a persistence write, so skip it in high-throughput processes, and it adds nothing when the tracing level is none (the instance is not persisted).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
