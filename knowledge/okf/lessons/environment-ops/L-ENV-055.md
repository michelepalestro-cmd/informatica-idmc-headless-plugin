---
type: "IDMC Lesson"
title: "docker exec with a redirected script does nothing through run-command"
description: "An earlier note said `docker exec -i <container> ..."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-055"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
status: "deprecated"
superseded_by: "/lessons/environment-ops/L-ENV-004.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# docker exec with a redirected script does nothing through run-command

An earlier note said `docker exec -i <container> ... < /tmp/x.py` no-ops when sent through run-command. It worked through a managed run-command on 2026-09-23 (it created tracker comments); the earlier failure was most likely a different problem in that call. Was believed to 2026-09-22; overturned by [L-ENV-004](../environment-ops/L-ENV-004.md).

# Evidence

Earlier note[^evidence]

[^evidence]: Field evidence
