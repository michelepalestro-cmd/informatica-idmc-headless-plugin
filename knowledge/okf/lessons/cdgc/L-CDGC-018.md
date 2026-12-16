---
type: "IDMC Lesson"
title: "The catalog-source list can come back empty: keep your own name-to-id map"
description: "The list call has returned 0 items while MCC showed the sources: once before the full header set was sent, and once for a service login after a wave of renames."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-018"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The catalog-source list can come back empty: keep your own name-to-id map

The list call has returned 0 items while MCC showed the sources: once before the full header set was sent, and once for a service login after a wave of renames. Keep a local map of source names to ids from the create responses, cross-check the UI, and never let a script conclude "missing" from an empty list. The renames in that case had to be finished in the DGC UI (ids unchanged); renaming by PUT was not tried.

# Evidence

0 items vs 4 in the UI (2026-06-27); empty list for the service login (2026-09-26)[^evidence]

[^evidence]: Field evidence
