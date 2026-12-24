---
type: "IDMC Lesson"
title: "Reorganize a project into run-order step folders headless, keeping ids, task links and history"
description: "To make a pipeline readable in Explore: (1) read the taskflow's `tasks[]` (`GET /api/v2/workflow/<id>`) for the run order; (2) create one folder per step with `POST /public/core/v3/projects/<projectId>/folders {name, de…"
tags: ["cdi", "recipe", "XFER_200"]
x-idmc-id: "L-CDI-332"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reorganize a project into run-order step folders headless, keeping ids, task links and history

To make a pipeline readable in Explore: (1) read the taskflow's `tasks[]` (`GET /api/v2/workflow/<id>`) for the run order; (2) create one folder per step with `POST /public/core/v3/projects/<projectId>/folders {name, description}`, named `0 - <taskflow>`, `1 - <step>` ... and a last folder for shared DQ rule specs and cleanses, so the UI sorts them in run order; (3) move each mapping together with its mapping task into its step folder with FRS `MoveEntities` ([L-CDI-016](../cdi/L-CDI-016.md); check every `value[].resultValue` is XFER_200, [L-MIG-079](../migration/L-MIG-079.md)); (4) give the mapping and its task ONE description, `Step N of M. <source> -> <what> -> <target>`, with `PATCH /frs/v1/Documents('<v3 id>') {"description": ...}` (204 for mappings, mapping tasks and linear taskflows; v3 objects and the MCP mapping-details read show it at once); (5) delete the emptied folders ([L-MIG-133](../migration/L-MIG-133.md)); (6) read back the taskflow: same task ids, same order, stop-on-error unchanged. Do not rename assets in the same pass: names are what scripts, run sheets and catalog lineage use, and a rename needs a catalog rescan. Write a dry-run-by-default script with `--execute --expect-org` and save every asset's old path and description first as the undo record.

# Evidence

16 assets moved into 6 step folders, 9 descriptions PATCHed (204), taskflow read back unchanged (one org)[^evidence]

[^evidence]: Field evidence
