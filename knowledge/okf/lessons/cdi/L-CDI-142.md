---
type: "IDMC Lesson"
title: "The swap gate: story suite green, swap in place, plan v2, re-gate, then delete"
description: "1."
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-142"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The swap gate: story suite green, swap in place, plan v2, re-gate, then delete

1. The application's end-to-end story suite at 100% on the current stack. 2. Retarget the new mappings to live targets (swap packages, same GUID). 3. Update the taskflows in place. 4. Switch the orchestrator to the new plan. 5. Run the story suite again. 6. Only then delete the old tasks, with an export backup. Each step has its own rollback: the saved workflow bodies, the old plan file, and the saved mapping packages.

# Evidence

a staged swap process with rollback for every step (applied up to the swap packages)[^evidence]

[^evidence]: Field evidence
