---
type: "IDMC Lesson"
title: "Service-connector action inheritance: isAbstract base actions, inherits=, and inheritanceMetadata inherit|extend|overwrite"
description: "Declare shared plumbing once as `<action name=\"baseGet\" isAbstract=\"true\">` (base URL, auth header, a nogen `token` or `session_id` input) and derive concrete actions with `inherits=\"baseGet\"`."
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-191"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Service-connector action inheritance: isAbstract base actions, inherits=, and inheritanceMetadata inherit|extend|overwrite

Declare shared plumbing once as `<action name="baseGet" isAbstract="true">` (base URL, auth header, a nogen `token` or `session_id` input) and derive concrete actions with `inherits="baseGet"`. Each child carries `<inheritanceMetadata>` sections (`input/inputParameters`, `output/outputFields`, `restSimpleBinding` with `body`, `httpHeaders`, `otherParams`) whose `<attribute name=... type="header|parameter|url|content" inherit="inherit|extend|overwrite"/>` decide what is taken over; `url` with `inherit="extend"` appends the child's relative URL (for example `accounts({$account_id})`) to the base URL. Vendor connectors use this for OAuth bearer headers, SOAP envelopes and JWT-signed calls (324 inheriting actions in the registry).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
