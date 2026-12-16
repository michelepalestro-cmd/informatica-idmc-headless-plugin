---
type: "IDMC Lesson"
title: "Moving Docker's data-root does not move containerd: the OS disk keeps filling on a host shared with a Secure Agent"
description: "On a host where Docker's data-root had already been moved to a data disk (`sudo docker info --format '{{.DockerRootDir}}'` showed the data mount), the OS disk still filled to 92% and then 100%: containerd's own store (`…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-071"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-14"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Moving Docker's data-root does not move containerd: the OS disk keeps filling on a host shared with a Secure Agent

On a host where Docker's data-root had already been moved to a data disk (`sudo docker info --format '{{.DockerRootDir}}'` showed the data mount), the OS disk still filled to 92% and then 100%: containerd's own store (`/var/lib/containerd`, image content and snapshots) had stayed on the root disk and held about 65 GB. Check both paths (`sudo du -sh /var/lib/containerd`) and move containerd's store to the data disk too: stop docker and containerd, copy the store, point `root` in `/etc/containerd/config.toml` at the new path (or bind-mount it), add the same `RequiresMountsFor=<mount>` drop-in used for docker.service ([L-ENV-032](../environment-ops/L-ENV-032.md)), start both and verify (the exact commands of the recorded move were not kept, so treat this as the standard method). Expect the disk pressure to move to the data volume next, and reclaim space in a safe order: `sudo docker builder prune -f` first (build cache only, nothing live); review unused non-dangling images and unreferenced volumes before removing anything, never blind-prune them; backup folders are the owner's decision. A Secure Agent on the same host needs its own free-disk headroom (about 20 GB, [L-AGENT-052](../agent/L-AGENT-052.md)), so watch both volumes.

# Evidence

Root disk at 92%, then 100% (17 MB free) with Docker's data-root already on the data disk; the containerd store on root held 65 GB; after relocation root sat at 15% (53 GB free) and the data volume reached 97%; a builder prune freed 7.9 GB with no running container affected[^evidence]

[^evidence]: Field evidence
