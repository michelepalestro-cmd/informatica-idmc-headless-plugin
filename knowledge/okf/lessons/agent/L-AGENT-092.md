---
type: "IDMC Lesson"
title: "Parse the keyword from consoleAgentManager getStatus, not its last line"
description: "`./consoleAgentManager.sh getStatus` prints the status keyword on the first line (`READY`, or `NOT_ALL_SERVICES_ARE_RUNNING_OR_STOPPED`), then a 'Detail:' block with counts (Running, Restart, Deploying ...) and a traili…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-092"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parse the keyword from consoleAgentManager getStatus, not its last line

`./consoleAgentManager.sh getStatus` prints the status keyword on the first line (`READY`, or `NOT_ALL_SERVICES_ARE_RUNNING_OR_STOPPED`), then a 'Detail:' block with counts (Running, Restart, Deploying ...) and a trailing blank line. A monitor that takes `tail -1` reads an empty string and raises a false alert. Take the first line that matches `^[A-Z_]+$`, and read the `Restart` count when you need to tolerate a known-looping service.

# Evidence

False alert every 15 min fixed by parsing the keyword (2026-09-30)[^evidence]

[^evidence]: Field evidence
