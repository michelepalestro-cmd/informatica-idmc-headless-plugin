---
type: "IDMC Lesson"
title: "Always sudo docker when the login user is not in the docker group"
description: "Non-sudo `docker ps` or `docker info` from a user outside the docker group silently returns 0 containers and an empty DockerRootDir, which looks exactly like \"the stack is down\"."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-11"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Always sudo docker when the login user is not in the docker group

Non-sudo `docker ps` or `docker info` from a user outside the docker group silently returns 0 containers and an empty DockerRootDir, which looks exactly like "the stack is down". Check container state with `sudo docker ...` only.

# Evidence

A false '0 containers' reading mid-incident; sudo showed 26 of 29 containers up[^evidence]

[^evidence]: Field evidence
