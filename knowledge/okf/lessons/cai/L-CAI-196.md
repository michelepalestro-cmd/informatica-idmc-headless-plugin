---
type: "IDMC Lesson"
title: "Parse a JSON reply that contains control characters: read $RESTResponse/*:payload, scrub, util:parseJSON in try/catch"
description: "When a REST reply carries control characters that break the built-in JSON-to-XML conversion, give the output field its own XQuery: `let $p := fn:replace($RESTResponse/*:payload/text(), \"(\\\\u0001|\\\\u000b|\\\\u0003|\\\\u001b|…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-196"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parse a JSON reply that contains control characters: read $RESTResponse/*:payload, scrub, util:parseJSON in try/catch

When a REST reply carries control characters that break the built-in JSON-to-XML conversion, give the output field its own XQuery: `let $p := fn:replace($RESTResponse/*:payload/text(), "(\\u0001|\\u000b|\\u0003|\\u001b|\\u0010)", '') let $x := try { util:parseJSON($p) } catch * { () } return <root>{$x}</root>`. `$RESTResponse/*:payload` is the raw body; a failed parse yields an empty root instead of a fault. The vendor Facebook and Instagram connectors use it on every read action, together with a URL built by `{string-join(($ServiceURI,$Version,$id),'/')}`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
