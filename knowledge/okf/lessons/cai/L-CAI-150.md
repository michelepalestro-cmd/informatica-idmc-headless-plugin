---
type: "IDMC Lesson"
title: "A JSON REST response comes into a CAI process as XML, without its key order"
description: "A service connector action calling a JSON API returns `entireResponse` as XML (`<data><_1>...</_1></data>` for arrays), not JSON, so read it with XQuery/XPath."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-150"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A JSON REST response comes into a CAI process as XML, without its key order

A service connector action calling a JSON API returns `entireResponse` as XML (`<data><_1>...</_1></data>` for arrays), not JSON, so read it with XQuery/XPath. The JSON-to-XML conversion does not keep the key order, so a positional read picks the wrong element: for an IDMC activity-log response, strip the nested `<entries>...</entries>` block before reading the top-level runId, state and endTime, or select them by name.

# Evidence

Activity-log polling in a process read a child entry's state until the nested block was stripped (2026-10-16)[^evidence]

[^evidence]: Field evidence
