---
type: "IDMC Lesson"
title: "Rewrite logical dataset names to physical ones per mode (live or shadow)"
description: "Write mapping SQL against logical dataset names (`raw.`, `staging.`, `<gold>.`)."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-085"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rewrite logical dataset names to physical ones per mode (live or shadow)

Write mapping SQL against logical dataset names (`raw.`, `staging.`, `<gold>.`). At build time rewrite each one to `` `<cloud-project>`.<physical>. `` with a regex that skips names already qualified: `(?<![\w`.])<logical>\.`. A shadow mode maps every logical dataset to a shadow twin, so the whole chain can be built, run and compared without touching what apps read. Keep one mapping dict per mode.

# Evidence

a shadow build produced a full parallel chain for parity tests[^evidence]

[^evidence]: Field evidence
