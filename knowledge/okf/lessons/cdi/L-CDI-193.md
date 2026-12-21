---
type: "IDMC Lesson"
title: "Whether an advanced taskflow can be published over REST"
description: "No route is known that publishes an advanced taskflow created by API."
tags: ["cdi", "wall"]
x-idmc-id: "L-CDI-193"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Whether an advanced taskflow can be published over REST

No route is known that publishes an advanced taskflow created by API. Whether a body swapped into a designer-created shell publishes was not settled. Build on linear taskflows or controller staging ([L-CDI-069](../cdi/L-CDI-069.md), [L-CDI-125](../cdi/L-CDI-125.md)).

# Evidence

July: every publish route 404; one July report of `publicationStatus=published` read back over REST, with no endpoint named; September: `asset/v1/publish` faulted `AvrEntryNotFoundFault` for API-made taskflows[^evidence]

[^evidence]: Field evidence
