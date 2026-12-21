---
type: "IDMC Lesson"
title: "Bind mounts are resolved at container start: recreate after fixing a mounted file"
description: "If a container mounts a credential or config file that was missing or wrong at start, fixing the file on the host does not reach the running container: run `docker compose up -d --force-recreate <service>` (a plain `doc…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-027"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bind mounts are resolved at container start: recreate after fixing a mounted file

If a container mounts a credential or config file that was missing or wrong at start, fixing the file on the host does not reach the running container: run `docker compose up -d --force-recreate <service>` (a plain `docker restart` does not reload `env_file` either) and check the logs. When the mount source does not exist, Docker creates an empty directory in its place, the container still shows Up (healthy), and the app fails with `[Errno 21] Is a directory`; recreate every container that mounts it, not only the first one.

# Evidence

A pipeline was dead for 38 hours behind healthy containers; two sibling containers kept failing until also recreated[^evidence]

[^evidence]: Field evidence
