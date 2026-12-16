---
type: "IDMC Lesson"
title: "Compute values inside a connector call: otherParams with nogen=\"true\" are chained local variables (JWT HS256 example)"
description: "`<otherParam name=\"x\" nogen=\"true\">{XQuery}</otherParam>` is evaluated but not sent, and later otherParams, headers and the URL can reference `$x`."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-192"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Compute values inside a connector call: otherParams with nogen="true" are chained local variables (JWT HS256 example)

`<otherParam name="x" nogen="true">{XQuery}</otherParam>` is evaluated but not sent, and later otherParams, headers and the URL can reference `$x`. The vendor's Zoom connector builds an HS256 JWT this way: `dateNowSec = floor(date:now() div 1000)` (date:now() is epoch ms), `header = util:base64EncodeUrl('{"alg":"HS256","typ":"JWT"}', "UTF-8")`, a payload template, `messageToSign = concat($header,'.',replace(util:base64EncodeUrl($payload),'\n',''))`, signature `dsig:hmacSHA256signature($messageToSign, $apiSecret, "Base64")` made URL-safe with `translate(...,'+/','-_')` and `=` stripped, then header `Authorization: Bearer {$token}`. The same idiom computes epoch query parameters such as `xs:int((xs:dateTime($dt) - xs:dateTime('1970-01-01T00:00:00')) div xs:dayTimeDuration('PT1S'))`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
