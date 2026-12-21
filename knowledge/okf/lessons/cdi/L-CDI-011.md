---
type: "IDMC Lesson"
title: "The v3 objects type filter is not validated: an unknown type returns 0"
description: "`GET /public/core/v3/objects?q=type=='<X>'` returns an empty list, not an error, when `<X>` is not a real type name."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-011"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v3 objects type filter is not validated: an unknown type returns 0

`GET /public/core/v3/objects?q=type=='<X>'` returns an empty list, not an error, when `<X>` is not a real type name. Sweep candidate type names, or list everything unfiltered and group by type on the client.

# Evidence

an audit filtering `type=='DBMI'` missed 23 `DBMI_TASK` objects[^evidence]

[^evidence]: Field evidence
