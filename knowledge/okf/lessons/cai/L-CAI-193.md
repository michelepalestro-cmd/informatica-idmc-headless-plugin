---
type: "IDMC Lesson"
title: "nogen marks inputs the connector must not auto-send; other inputs of a GET go out as query parameters"
description: "In generated (Swagger-import) service connectors every input consumed in the URL path or a header carries `nogen=\"true\"` (path params are named `<x>PathParam`, e.g."
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-193"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# nogen marks inputs the connector must not auto-send; other inputs of a GET go out as query parameters

In generated (Swagger-import) service connectors every input consumed in the URL path or a header carries `nogen="true"` (path params are named `<x>PathParam`, e.g. `{$vendorIdPathParam}`), while inputs without nogen and not referenced in the URL are generated into the request: on a GET they become query parameters (e.g. `GET .../query` with inputs profileId and queryType and no query string in the url), on a POST the single reference input becomes the body. Every binding carries `multiUsing="semicolonSeparated"` (how multi-valued inputs are joined). A continuation-token pager is modelled the same way: an optional nogen input `X-Pagination-Token` mapped to the header `X-Pagination-Token: {$X-Pagination-Token}`, absent on the first call, looped by the process.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
