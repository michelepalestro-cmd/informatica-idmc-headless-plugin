---
type: "IDMC Lesson"
title: "Wait step with a period taken from a field"
description: "`<duration source=\"formula\"><expression language=\"XQuery\">concat('PT', $temp.secs, 'S')</expression></duration>` works, and so does `<arg name=\"value\">{$temp.secs}</arg>`; `<arg source=\"field\">` and `<arg source=\"formul…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-134"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Wait step with a period taken from a field

`<duration source="formula"><expression language="XQuery">concat('PT', $temp.secs, 'S')</expression></duration>` works, and so does `<arg name="value">{$temp.secs}</arg>`; `<arg source="field">` and `<arg source="formula">` are taken literally and fail at run time with 'String "PTtemp.secsS" is not a valid xsd:duration'.

# Evidence

4 variants run on a Secure Agent: 2 waited 2.0 s, 2 failed (2026-10-08)[^evidence]

[^evidence]: Field evidence
