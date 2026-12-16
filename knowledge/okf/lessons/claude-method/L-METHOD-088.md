---
type: "IDMC Lesson"
title: "Never paste tokens, cookies or browser Network-tab requests into chat"
description: "A Network-tab dump carries `Cookie:` and `Authorization:` headers, and session cookies are full account credentials that bypass the password and MFA."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-088"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never paste tokens, cookies or browser Network-tab requests into chat

A Network-tab dump carries `Cookie:` and `Authorization:` headers, and session cookies are full account credentials that bypass the password and MFA. Share the error text, not the request. Credentials come from environment variables read at run time or from a file path, never from file contents or literals in scripts. If a secret is exposed anyway: say so, tell the user to rotate it and log out, and do not use or store it. Org ids, pod names, agent ids and host addresses are configuration, not secrets.

# Evidence

Environment-trap rules of the reference skill[^evidence]

[^evidence]: Field evidence
