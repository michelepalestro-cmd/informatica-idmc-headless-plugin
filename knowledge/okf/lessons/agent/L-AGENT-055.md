---
type: "IDMC Lesson"
title: "The downloads folder is a re-fetchable installer cache: never clean it by name"
description: "`<agent_home>/downloads` holds 19-20 GB of installer packages that the agent re-fetches when needed."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-055"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "deprecated"
superseded_by: "/lessons/agent/L-AGENT-094.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The downloads folder is a re-fetchable installer cache: never clean it by name

`<agent_home>/downloads` holds 19-20 GB of installer packages that the agent re-fetches when needed. Its folder names do not map onto `apps/` service names, so a name-matched cleanup reclaimed only about 200 MB and risks deleting files under an in-flight install. Safe options: clear it entirely only when no engine is DEPLOYING, or move the packages the current appspecs do not reference into a hold folder and delete them after the first good run. Size the disk up front instead. Installed services run from those package folders, so a keep-newest prune put 14 of 20 services into ERROR and saved no space ([L-AGENT-094](../agent/L-AGENT-094.md)). Was believed 2026-07-08 to 2026-09-28; overturned by [L-AGENT-094](../agent/L-AGENT-094.md).

# Evidence

19 GB cleared on a full disk (2026-07-08); 200 MB from a name match (2026-07-26); 13.2 GB moved aside (2026-09-28)[^evidence]

[^evidence]: Field evidence
