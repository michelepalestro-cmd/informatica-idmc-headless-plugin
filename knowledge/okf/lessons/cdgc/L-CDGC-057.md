---
type: "IDMC Lesson"
title: "Resolve identities with an ES terms query on core.externalId: slash ids break GET-by-path"
description: "Asset external ids contain slashes, e.g."
tags: ["cdgc", "gotcha", "400"]
x-idmc-id: "L-CDGC-057"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Resolve identities with an ES terms query on core.externalId: slash ids break GET-by-path

Asset external ids contain slashes, e.g. `<catalogSourceId>://<db>/<schema>/<table>/<column>~com.infa.odin.models.relational.Column`, so a GET or PATCH with one in the URL path fails with 400 (encoded slashes) or does not resolve. Resolve with `POST .../data360/search/api/v1/search` and `{"query":{"terms":{"core.externalId":["<externalId>"]}}}` (or `term`), take `hits.hits[0].sourceAsMap["core.identity"]`, and address `.../assets/<identity>?scheme=internal`. Slash-free external ids (`DOM-<n>`, `BT-<n>`, classification ids) do work in the path with `?scheme=external`.

# Evidence

400 on the path GET; every link, classification and description update of two orgs resolved its identity by search[^evidence]

[^evidence]: Field evidence
