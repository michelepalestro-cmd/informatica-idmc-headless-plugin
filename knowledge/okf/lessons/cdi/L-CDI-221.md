---
type: "IDMC Lesson"
title: "A mapping-task post-processing command that starts background work must detach it from the command's stdout/stderr, or the post-session step waits for it"
description: "The agent runs postProcessingCmd through a shell and reads its output until EOF."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-221"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping-task post-processing command that starts background work must detach it from the command's stdout/stderr, or the post-session step waits for it

The agent runs postProcessingCmd through a shell and reads its output until EOF. A child process that inherits stdout keeps the step (and the task) open until the child ends. Start follow-up work (a BI refresh, a quality snapshot) in a new session with stdin from /dev/null and stdout/stderr to a log file (e.g. Python subprocess.Popen(..., start_new_session=True, stdin=DEVNULL, stdout=logfile, stderr=STDOUT)); the step then returns at once. Remember the post command runs only after a successful session.

# Evidence

Live mapping task on a Linux Secure Agent: post step returned in ~1 s while the detached hooks ran 2-40 s afterwards and logged to their own file.[^evidence]

[^evidence]: Field evidence
