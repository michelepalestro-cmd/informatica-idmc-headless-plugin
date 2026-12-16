---
type: "IDMC Lesson"
title: "Continuous CDC moves the cost into IDMC consumption"
description: "Moving from batch to continuous CDC keeps warehouse cost small (and cappable) but makes IDMC the growing cost line, because continuous ingestion keeps consuming IPUs (CDC meters per million rows, front-loaded: 6.5 for t…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-011"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-28"}]
stale_after: "2026-10-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Continuous CDC moves the cost into IDMC consumption

Moving from batch to continuous CDC keeps warehouse cost small (and cappable) but makes IDMC the growing cost line, because continuous ingestion keeps consuming IPUs (CDC meters per million rows, front-loaded: 6.5 for the first 15M). Model CDC explicitly, in IPUs per month from the expected change volume.

# Evidence

Planning estimate (2026-06-28)[^evidence]

[^evidence]: Field evidence
