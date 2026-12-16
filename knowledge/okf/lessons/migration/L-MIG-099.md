---
type: "IDMC Lesson"
title: "IDMC source-control limits and pull traps: 800 objects per check-in, a branch that already exists, an empty repo, case-insensitive names"
description: "Use an empty repository with no `Explore` folder and a branch that already exists (a blank branch name means master or main); on save IDMC writes a small readme into the repository."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-099"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IDMC source-control limits and pull traps: 800 objects per check-in, a branch that already exists, an empty repo, case-insensitive names

Use an empty repository with no `Explore` folder and a branch that already exists (a blank branch name means master or main); on save IDMC writes a small readme into the repository. Limits: 50 MB and at most 800 objects per check-in, at most 1,000 objects per container, and cloud-hosted GitLab check-ins of more than 100 objects fail after about 30 minutes, so batch them. A pull deletes objects that are not in the selected version, does not bring dependent objects, fails when a project holds names differing only by case (`sales` and `SALES`), and in a read-only org can silently overwrite local edits. The docs also warn that GitLab can show incorrect commit history in pull and compare. Count the scope first with v3 objects queries.

# Evidence

Vendor best-practice and limits pages read 2026-10-02; scope counted live: 195 objects across three projects, none source-controlled yet[^evidence]

[^evidence]: Field evidence
