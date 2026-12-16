---
type: "IDMC Lesson"
title: "Read one asset with chosen segments; walk the tree through neighborhood"
description: "`GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<identity>?scheme=internal&segments=<list>`; segments include `summary`, `systemAttributes`, `selfAttributes`, `customAttributes`, `neighborho…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-075"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read one asset with chosen segments; walk the tree through neighborhood

`GET https://idmc-api.<domain>.informaticacloud.com/data360/search/v1/assets/<identity>?scheme=internal&segments=<list>`; segments include `summary`, `systemAttributes`, `selfAttributes`, `customAttributes`, `neighborhood`, `dataClassification` or `all`. `scheme=external` works for slash-free external ids. `neighborhood` lists typed edges (ParentChild confirmed) to walk Resource > Database > Schema > Table/View > Column. A classification asset's `selfAttributes.core.sensitivity` is CDGC's own rating (e.g. Email = MEDIUM), which lets a script count PII columns as those whose classification is MEDIUM, HIGH or CRITICAL.

# Evidence

Coverage walks over three sources of two types[^evidence]

[^evidence]: Field evidence
