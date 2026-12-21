---
type: "IDMC Lesson"
title: "Reachability is not authentication: know which one failed"
description: "An `SSH-2.0-OpenSSH_...` banner means the port is open; `Permission denied (publickey)` means the port was never the problem; a timeout means network or firewall."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-012"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reachability is not authentication: know which one failed

An `SSH-2.0-OpenSSH_...` banner means the port is open; `Permission denied (publickey)` means the port was never the problem; a timeout means network or firewall. `ssh -v` lists "Authentications that can continue": if it says only `publickey`, no pasted password helps. A provider's web console connects from the provider's infrastructure, so narrowing port 22 to user IPs silently breaks it (`Timed out while waiting for handshake`); keep it reachable before narrowing. Account-level SSH keys at a provider apply only to newly created instances. A long key pasted into a terminal can wrap and write a broken `authorized_keys` line that sshd silently ignores: split it into two shell variables, rejoin with `printf`, keep the directory 700 and the file 600, and verify with `ssh-keygen -lf`.

# Evidence

Environment-trap rules recorded during an agent install[^evidence]

[^evidence]: Field evidence
