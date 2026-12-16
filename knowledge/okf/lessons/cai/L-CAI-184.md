---
type: "IDMC Lesson"
title: "Large OpenAPI files: split by tag before creating service connectors"
description: "A Swagger file with hundreds of paths and several MB is impractical to import as one service connector."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-184"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Large OpenAPI files: split by tag before creating service connectors

A Swagger file with hundreds of paths and several MB is impractical to import as one service connector. The vendor's Swagger Splitter (`java -jar SwaggerSplitter.jar -s|-a <swagger.json>`) writes one Swagger file per tag, each with only its operations and the types they use, into `output_swaggers_<name>/` (the run fails if that folder exists); `-s` groups by each operation's first tag and `-a` by all its tags. Import each part as its own connector. Any script that filters `paths` by tag and keeps the referenced `definitions` does the same job.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
