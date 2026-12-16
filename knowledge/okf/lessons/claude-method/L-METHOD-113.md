---
type: "IDMC Lesson"
title: "`pkill -f <pattern>` in a remote command kills its own shell; a local file named like a stdlib module shadows it"
description: "A command line that contains the pattern it passes to `pkill -f` (or to a grep feeding kill) matches itself, so the shell dies and the rest of the command never runs, with no output."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-113"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# `pkill -f <pattern>` in a remote command kills its own shell; a local file named like a stdlib module shadows it

A command line that contains the pattern it passes to `pkill -f` (or to a grep feeding kill) matches itself, so the shell dies and the rest of the command never runs, with no output. Kill by PID or with a pattern the command line cannot contain (for example `[w]orker_`). Separately, a helper script saved as `xml.py` in a folder shadows the standard `xml` package for every script run from that folder (ModuleNotFoundError: 'xml' is not a package). A VM reboot clears /tmp, so staged work files there vanish.

# Evidence

silent empty output twice; 'xml' shadowing reproduced; /tmp empty after a resize reboot[^evidence]

[^evidence]: Field evidence
