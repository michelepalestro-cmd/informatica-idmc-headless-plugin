---
type: "IDMC Lesson"
title: "Secrets inside a CAI app connection can only be set in the UI"
description: "A connection-asset REST call returned 403 and processes rejected the key as an input, so one UI edit per connection secret was planned."
tags: ["cai", "wall", "403"]
x-idmc-id: "L-CAI-103"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-061.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Secrets inside a CAI app connection can only be set in the UI

A connection-asset REST call returned 403 and processes rejected the key as an input, so one UI edit per connection secret was planned. Rebuilding the connection and importing it with OVERWRITE changed secrets headless in September. Was believed 2026-07-08 to 2026-09-25; overturned by [L-CAI-061](../cai/L-CAI-061.md).

# Evidence

403 and rejection verified three ways (2026-07-08)[^evidence]

[^evidence]: Field evidence
