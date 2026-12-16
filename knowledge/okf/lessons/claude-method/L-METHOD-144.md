---
type: "IDMC Lesson"
title: "Publishing scrubbers need a rule for every identifier class: a payment account id passed one, and compiled Python caches carried the author's home path"
description: "A build script that published a skill from internal lessons scrubbed org names, IPs, emails and paths but had no rule for payment-provider account ids, so one went out in a reference file and was copied to 7 places."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-144"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-10"}]
stale_after: "2027-03-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Publishing scrubbers need a rule for every identifier class: a payment account id passed one, and compiled Python caches carried the author's home path

A build script that published a skill from internal lessons scrubbed org names, IPs, emails and paths but had no rule for payment-provider account ids, so one went out in a reference file and was copied to 7 places. Separately, 42 .pyc files in three __pycache__ folders embedded the author's absolute home path. Before publishing: delete __pycache__ and add `__pycache__/` and `*.pyc` to .gitignore, add patterns for every vendor id format you handle (payment, cloud subscription, org ids), scan binaries and Office metadata too, and run the secret scan as the last step before push.

# Evidence

1 account id in 7 copies; 42 .pyc files with the user path; a live secret key also found in a plain-text archive file (rotation advised); final scan CLEAN on 643 files (2026-11-03 to 2026-11-10)[^evidence]

[^evidence]: Field evidence
