---
type: "IDMC Lesson"
title: "Prove a server-side fault with a same-session asymmetry test, and diagnose from both ends"
description: "To show a failure is the platform's and not your automation's, make the identical call with the same session and endpoint on a case that should work and one that fails (for example a re-publish versus a first publish);…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-051"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove a server-side fault with a same-session asymmetry test, and diagnose from both ends

To show a failure is the platform's and not your automation's, make the identical call with the same session and endpoint on a case that should work and one that fails (for example a re-publish versus a first publish); a deterministic split, plus the vendor UI failing the same way, is strong evidence for a support ticket. When an API error is ambiguous, reproduce the operation outside IDMC (run the JDBC driver on the agent host with the same URL, read the target database's own auth log) to separate "the platform will not do it" from "my body is wrong".

# Evidence

A CAI first-publish 500 versus re-publish 200 reproduced; a connector's no-password behaviour proven from both ends[^evidence]

[^evidence]: Field evidence
