---
type: "IDMC Lesson"
title: "Service connector XML: otherParams before httpHeaders, a body on POST, a form-encoded token call"
description: "In a `restSimpleBinding`, `otherParams` must come before `httpHeaders`, and a POST action needs a `<body>`."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-023"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Service connector XML: otherParams before httpHeaders, a body on POST, a form-encoded token call

In a `restSimpleBinding`, `otherParams` must come before `httpHeaders`, and a POST action needs a `<body>`. Bodies can be literal templates such as `<body>{$payload}</body>` or generated (`<body generateUsing="JSON" .../>`). Send an OAuth client-credentials token request as a form-encoded body (`Content-Type: application/x-www-form-urlencoded`), not as query parameters, so the client secret never sits in a URL; in the working builder the `&` separators of that body were written as `&amp;amp;` inside the Entry XML.

# Evidence

token calls and upserts succeeded after the change (2026-09-25)[^evidence]

[^evidence]: Field evidence
