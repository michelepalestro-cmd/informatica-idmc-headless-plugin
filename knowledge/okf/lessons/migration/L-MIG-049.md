---
type: "IDMC Lesson"
title: "Write the rollback before the cutover, one command per step"
description: "Rebind the source schedules from the snapshot and unbind the target; stop the new CDC job and resume the old one on the same slot; restore the callers from the flip backup (and rebuild); turn off any new execution flag."
tags: ["migration", "process"]
x-idmc-id: "L-MIG-049"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Write the rollback before the cutover, one command per step

Rebind the source schedules from the snapshot and unbind the target; stop the new CDC job and resume the old one on the same slot; restore the callers from the flip backup (and rebuild); turn off any new execution flag. Keep the source org's objects, stopped jobs and agent in place through the soak. Rolling back into the source only works while its account exists and is under its monthly job cap, and CDC rollback ends once the old job is undeployed or its slot dropped.

# Evidence

rollback commands staged in the cutover report (2026-09-28); CDC rollback deliberately closed after a split (2026-09-29)[^evidence]

[^evidence]: Field evidence
