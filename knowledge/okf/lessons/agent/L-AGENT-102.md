---
type: "IDMC Lesson"
title: "Move a Linux Secure Agent to a bigger host by copying its install directory: same agent id, same runtime environment, no re-registration"
description: "To move an agent to a new VM (for example a host that cannot be resized because the bigger size has a smaller disk), create the new host with the same OS release, the same agent user and UID/GID, the same install path a…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-102"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Move a Linux Secure Agent to a bigger host by copying its install directory: same agent id, same runtime environment, no re-registration

To move an agent to a new VM (for example a host that cannot be resized because the bigger size has a smaller disk), create the new host with the same OS release, the same agent user and UID/GID, the same install path and the same hostname. rsync the whole agent home live first (-aHAX --numeric-ids), then stop any CDC jobs with job/stop, stop the old agent service, rsync the delta (seconds), and start the service on the new host. It came back as the same agent id in the same runtime environment, with every engine RUNNING in about a minute; third-party drivers under ext/, host-side fixes and the embedded process-engine database came along, and nothing in IDMC changed. Then repoint anything that reached the old host by IP (SSH tunnels, file pushes, source-side IP allow lists such as a Salesforce trusted range) and resume the CDC jobs. Rollback = stop the new service and start the old host. Keep the old host powered off, never both agents running.

# Evidence

17 GB agent moved; delta copy 24 s; agent active with 10/10 engines; CDC resumed with zero slot lag; a Postgres-reading mapping task succeeded on the new host (2026-10-19)[^evidence]

[^evidence]: Field evidence
