---
type: "IDMC Lesson"
title: "Baked versus mounted: what goes live when"
description: "Files copied into an image (`COPY` in the Dockerfile) go live only after that service is rebuilt; bind-mounted files change immediately; services behind compose profiles are built only with `--profile`, otherwise `run`…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-029"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-11"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Baked versus mounted: what goes live when

Files copied into an image (`COPY` in the Dockerfile) go live only after that service is rebuilt; bind-mounted files change immediately; services behind compose profiles are built only with `--profile`, otherwise `run` uses a stale image; build contexts cache aggressively, so use `build --no-cache <svc>` when source changed. Fixes made in a running container's writable layer survive a restart but not a rebuild or force-recreate: put them in the repository or image and record the commit. Mapping and taskflow definition files baked into an image are read from the image layer, so a volume mount over them does not take effect.

# Evidence

Stale images and unchanged pages until rebuilt; fixes lost after rebuilds[^evidence]

[^evidence]: Field evidence
