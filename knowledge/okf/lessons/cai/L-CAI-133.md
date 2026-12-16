---
type: "IDMC Lesson"
title: "Republishing a connection or connector marks every dependent process out-of-date"
description: "After a connection or service connector is republished, every process that uses it reads 'out-of-date' in `GET .../active-bpel/asset/v1/status`, although the runtime already uses the new connection; an OVERWRITE re-impo…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-133"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Republishing a connection or connector marks every dependent process out-of-date

After a connection or service connector is republished, every process that uses it reads 'out-of-date' in `GET .../active-bpel/asset/v1/status`, although the runtime already uses the new connection; an OVERWRITE re-import also sets each imported asset out-of-date. To end in a clean 'published' state, import only the objects you changed (`includeObjects`), publish in dependency order with the processes last, and stop the listeners over restadmin during the process republish ([L-CAI-122](../cai/L-CAI-122.md)), then start them again.

# Evidence

20 of 21 assets out-of-date after a full-package re-import; 21 of 21 published after a dependency-ordered republish (2026-10-08)[^evidence]

[^evidence]: Field evidence
