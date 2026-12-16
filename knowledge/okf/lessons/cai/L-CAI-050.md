---
type: "IDMC Lesson"
title: "The 10,000-activity execution limit returns 429 and blocks new instances for 15 minutes"
description: "When a process execution exceeds the activity execution limit (default 10,000 BPEL activities, counted at BPEL level, not designer steps; count the \"Executing [\" lines in the process log), invocations return `{\"error\":{…"
tags: ["cai", "law", "429"]
x-idmc-id: "L-CAI-050"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-12"}]
stale_after: "2027-01-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The 10,000-activity execution limit returns 429 and blocks new instances for 15 minutes

When a process execution exceeds the activity execution limit (default 10,000 BPEL activities, counted at BPEL level, not designer steps; count the "Executing [" lines in the process log), invocations return `{"error":{"code":429,"message":"The last execution of this process has exceeded the activity execution limit ..."}}` and no new instance is created for 15 minutes or until the process is republished. The cache is node-local, so one node can reject while another runs. At the limit a process is suspended (persistence Full or Persist; resuming it resets the count) or terminated (None, Brief, Final). The feature is tech preview. Keep loops bounded and pace high-volume traffic below the limit; a dedicated agent node keeps the counter away from other work.

# Evidence

documented: Invoke guide p.25, Monitor guide p.9; recorded as a known trap (2026-09-12) [doc][^evidence]

[^evidence]: Field evidence
