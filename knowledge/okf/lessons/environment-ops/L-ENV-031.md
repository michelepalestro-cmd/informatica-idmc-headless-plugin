---
type: "IDMC Lesson"
title: "A containerized Secure Agent registers under the container hostname"
description: "When the Secure Agent runs in a container, it registers in the org under the container's hostname; without `hostname: <agent-name>` in the compose file, the container id becomes the agent name."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-031"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A containerized Secure Agent registers under the container hostname

When the Secure Agent runs in a container, it registers in the org under the container's hostname; without `hostname: <agent-name>` in the compose file, the container id becomes the agent name. Agents running as native OS processes do not appear in `docker ps`: inventory hosts by the agent directory and by Java processes such as `Data_Integration_Server` or `Metadata_Platform_Service`. Agent state kept in Docker named volumes exists only in OS-disk snapshots, not in file-level backups, so snapshot or extract it before deleting a VM or the agent is silently de-registered.

# Evidence

A 27 GB agent volume existed only in an OS-disk snapshot; an undocumented agent was found by process inventory[^evidence]

[^evidence]: Field evidence
