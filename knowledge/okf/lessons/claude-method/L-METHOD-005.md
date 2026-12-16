---
type: "IDMC Lesson"
title: "Test login guards and patched services offline before deploying them"
description: "Before deploying a login or lockout change, unit-test the helper against a fake `urlopen` (success, 401, 503, rejected logins) in a temporary HOME with fake creds files, and count the network calls."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-005"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Test login guards and patched services offline before deploying them

Before deploying a login or lockout change, unit-test the helper against a fake `urlopen` (success, 401, 503, rejected logins) in a temporary HOME with fake creds files, and count the network calls. Run a patched service in a throwaway container built from the live image with `--network none` and a fake login server. Deploy only when every case passes.

# Evidence

11/11 cases for the org-aware helper and 14/14 for the staged service[^evidence]

[^evidence]: Field evidence
