---
type: "IDMC Lesson"
title: "After moving mappings, retarget the generator profile and give each spec its own folder"
description: "A mapgen profile names one default `folder` and its write guard (`guards.protectedFolders`) usually allows only that folder."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-333"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After moving mappings, retarget the generator profile and give each spec its own folder

A mapgen profile names one default `folder` and its write guard (`guards.protectedFolders`) usually allows only that folder. After a reorganization the next `mapgen deploy` is either refused by the guard or, if the old folder still exists, imports a second copy there. Add `"folder": {"name": "<step folder>", "guid": "<folder id>"}` to each mapping spec (a spec's folder overrides the profile's key by key), point the profile default at the first step folder, and widen the guard with one pattern for the step folders only (for example `^(?!<project>/[0-9] - )`). Test the pattern against an allowed folder, the old folder and another project, and run `mapgen lint` on every spec.

# Evidence

4 specs linted 0 errors; guard regex allowed the step folders and blocked the old folder and other projects[^evidence]

[^evidence]: Field evidence
