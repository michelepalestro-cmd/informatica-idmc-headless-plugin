---
type: "IDMC Lesson"
title: "Route 2 via the iics CLI: clone an exported mtTask.json and re-import it"
description: "A mapping task's source SQL and target table are plain editable fields in its exported `mtTask.json` (`customQuery`, `targetObject`), and one pass-through template mapping can serve many tasks."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-025"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Route 2 via the iics CLI: clone an exported mtTask.json and re-import it

A mapping task's source SQL and target table are plain editable fields in its exported `mtTask.json` (`customQuery`, `targetObject`), and one pass-through template mapping can serve many tasks. Export one working task, clone it per output (new `customQuery`, target, name and `frsGuid`), recompute checksums, and import with the Informatica `iics` CLI (`-r us` region, `type==MTT` filters, `--sync=true`). Then run with `POST /api/v2/job`.

# Evidence

18/18 cloned tasks listed by the CLI and ran state=1[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-179](../cdi/L-CDI-179.md)
