---
type: "IDMC Lesson"
title: "REST action body generators: UnwrappedJSON, JSON, Form (from otherParams), URL, or a literal template"
description: "Across 449 vendor connectors the `<body>` forms are `generateUsing=\"UnwrappedJSON\"` (3,858 actions: the single reference input is the JSON body, no wrapper), `generateUsing=\"JSON\"`, `generateUsing=\"Form\"` (64: the other…"
tags: ["cai", "fact", "449"]
x-idmc-id: "L-CAI-194"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REST action body generators: UnwrappedJSON, JSON, Form (from otherParams), URL, or a literal template

Across 449 vendor connectors the `<body>` forms are `generateUsing="UnwrappedJSON"` (3,858 actions: the single reference input is the JSON body, no wrapper), `generateUsing="JSON"`, `generateUsing="Form"` (64: the otherParams become form fields), `generateUsing="URL"`, each with `preserveJsonStringFormatting="true|false"`, an empty `<body/>` (send nothing, or the attachment input as raw bytes), or a literal XQuery template such as `<body>{{ "username": "{$username}", "password": "{$password}" }}</body>` or `{util:toJSON($req/*)}`. The OAuth client-credentials token action is `POST https://login.microsoftonline.com/{$tenant_id}/oauth2/token` with otherParams client_id, client_secret, grant_type, resource and `<body generateUsing="Form"/>`; its output field `property="access_token"` lifts one JSON property. Refines [L-CAI-023](../cai/L-CAI-023.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
