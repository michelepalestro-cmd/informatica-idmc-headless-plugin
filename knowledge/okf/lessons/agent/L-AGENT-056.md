---
type: "IDMC Lesson"
title: "Raise the DTM heap cloud-side (JVMOption1); a host pmrdtm.cfg edit lands in one DIS version directory only"
description: "For DTM OutOfMemory failures raise the heap, for example to `JVMOption1=-Xmx2048m`, and set it cloud-side as a DTM-type engine value through the agent.do form (L-AGENT-088): the cloud writes it into each new version's `…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-056"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Raise the DTM heap cloud-side (JVMOption1); a host pmrdtm.cfg edit lands in one DIS version directory only

For DTM OutOfMemory failures raise the heap, for example to `JVMOption1=-Xmx2048m`, and set it cloud-side as a DTM-type engine value through the agent.do form ([L-AGENT-088](../agent/L-AGENT-088.md)): the cloud writes it into each new version's `pmrdtm.cfg`. A host edit of `<agent_home>/apps/Data_Integration_Server/<disVersion>/ICS/main/bin/rdtm/pmrdtm.cfg` (keep a `.bak`) changes only that version directory: after a few version rolls several `<disVersion>` directories coexist, the first one you find is not necessarily the one serving, and an edit made in a retired directory changed nothing while the mapping kept failing with Java heap OOM. Find the running version from the youngest DIS JVM's command line (`for p in $(pgrep -u <agentuser> java); do tr '\0' '\n' < /proc/$p/cmdline | grep -oE 'apps/Data_Integration_Server/[0-9.]+'; done`) and check `JVMOption1` there. Any selections PUT ([L-AGENT-042](../agent/L-AGENT-042.md)) or cloud configuration save can roll DIS again and leave a host edit behind. The heap is agent-wide, not settable per task. Health checks should read the youngest DIS JVM and alert when its heap or pool value differs from the intended one ([L-AGENT-099](../agent/L-AGENT-099.md)), not on the version change itself.

# Evidence

OOM stopped and the affected tasks succeeded (2026-09-23); a host edit landed in the previous version directory while the next one ran and two sessions OOM'd; mirrored into the running version the same mapping ran solo OK (859 rows, parity 0/0); after the cloud-side save DIS rolled once more and the new version's pmrdtm.cfg carried the cloud-pushed JVMOption1 (2026-09-29)[^evidence]

[^evidence]: Field evidence
