---
type: "IDMC Lesson"
title: "AI Agent Runtime stuck DEPLOYING on Ubuntu 22.04: install unzip, libffi6, libreadline7 and libtinfo5"
description: "The AI Agent Runtime service sat in DEPLOYING because its `startup.sh` needs `unzip` and its bundled Python 3.13 needs `libffi.so.6` and `libreadline.so.7`, which Ubuntu 22.04 does not ship."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# AI Agent Runtime stuck DEPLOYING on Ubuntu 22.04: install unzip, libffi6, libreadline7 and libtinfo5

The AI Agent Runtime service sat in DEPLOYING because its `startup.sh` needs `unzip` and its bundled Python 3.13 needs `libffi.so.6` and `libreadline.so.7`, which Ubuntu 22.04 does not ship. Install `unzip`, `libffi6` (3.2.1-8), `libreadline7` (7.0-3) and `libtinfo5` side by side with the distro libraries (nothing is replaced); the runtime then boots. Undo: `apt-get remove libffi6 libreadline7 libtinfo5 unzip`.

# Evidence

Agent detail 20/20 services Up and Running after the install (2026-09-24)[^evidence]

[^evidence]: Field evidence
