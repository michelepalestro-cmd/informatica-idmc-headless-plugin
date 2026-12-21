---
type: "IDMC Lesson"
title: "Build a headless mapping with an Oracle target when your generator has no Oracle target type: copy the target shape from one UI-authored native Oracle target"
description: "A mapping generator that only knew warehouse and file targets had no Oracle target shape."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-301"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build a headless mapping with an Oracle target when your generator has no Oracle target type: copy the target shape from one UI-authored native Oracle target

A mapping generator that only knew warehouse and file targets had no Oracle target shape. Author one throwaway mapping with a native Oracle connector target in the designer, export it, and reshape the generated targets to match its target element and attributes; the import then came back valid and ran. A truncate-and-reload pattern worked: the session log shows `TRUNCATE TABLE <schema>.<table>`, the DataDirect Oracle wire-protocol writer and the Post SQL completing. Stamp every row with a run id, write one run-audit row per run, and verify the load row for row against the source (per key, per item, totals), not by counts alone.

# Evidence

import valid=true; first run 43,361 rows, 0 failed, 47 s; appended as a taskflow step (the taskflow then costs 4 jobs a run); Oracle matched the warehouse exactly: 111/111 orders, 101/101 items, 25/25 mart rows, 43,359 lines, same money total (2026-10-08)[^evidence]

[^evidence]: Field evidence
