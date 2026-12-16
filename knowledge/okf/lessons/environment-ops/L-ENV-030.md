---
type: "IDMC Lesson"
title: "Cloud default usernames in mount and key paths break portability"
description: "Absolute host paths such as `/home/<cloud-default-user>/<key>.json` in compose volume mounts work on one cloud (the default admin user differs: Azure images use one name, EC2 uses `ec2-user` or `ubuntu`, GCP derives it…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-030"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cloud default usernames in mount and key paths break portability

Absolute host paths such as `/home/<cloud-default-user>/<key>.json` in compose volume mounts work on one cloud (the default admin user differs: Azure images use one name, EC2 uses `ec2-user` or `ubuntu`, GCP derives it from the account) and break on another: the path does not exist, Docker creates an empty directory, the container starts and jobs fail. Use compose-project-relative paths (`./config/key.json`), Docker secrets or a secret manager, and audit every volume source (`docker compose config`) before moving a stack across clouds.

# Evidence

A stack moved between clouds failed silently on a cloud-specific key path[^evidence]

[^evidence]: Field evidence
