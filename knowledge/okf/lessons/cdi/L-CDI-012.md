---
type: "IDMC Lesson"
title: "v2-created mapping tasks do appear in the v3 objects list"
description: "By 2026-09-25/29 the v3 objects list returned every v2-created mapping task (type `MTT`)."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-012"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2-created mapping tasks do appear in the v3 objects list

By 2026-09-25/29 the v3 objects list returned every v2-created mapping task (type `MTT`). An earlier sweep that saw none was probably a filter or paging artifact. When a v3 count looks like zero, cross-check with `GET /api/v2/task?type=MTT` before concluding anything, including that an org was wiped.

# Evidence

a live v3 read listed 160 MTTs and 10 taskflows[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-175](../cdi/L-CDI-175.md)
