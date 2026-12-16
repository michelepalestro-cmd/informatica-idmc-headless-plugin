---
type: "IDMC Lesson"
title: "Key files mounted from absolute host paths break silently when a stack moves"
description: "A docker-compose bind mount of a service-account key from a cloud-specific absolute path (for example a default user's home on one cloud) creates an empty directory when the path does not exist on the new host; the cont…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-040"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-08"}]
stale_after: "2027-01-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Key files mounted from absolute host paths break silently when a stack moves

A docker-compose bind mount of a service-account key from a cloud-specific absolute path (for example a default user's home on one cloud) creates an empty directory when the path does not exist on the new host; the container starts, and jobs fail later with authentication errors or '[Errno 21] Is a directory'. Use project-relative paths, Docker secrets or a secret manager. A fixed file reaches a running container only after `docker compose up -d --force-recreate <service>`.

# Evidence

Broken mount found after a cross-cloud move (2026-09-08)[^evidence]

[^evidence]: Field evidence
