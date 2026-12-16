---
type: "IDMC Lesson"
title: "Derive every host from the login answer; never string-replace a pod literal"
description: "Take the pod base from the v2 `serverUrl` or the v3 `products[].baseApiUrl` and derive service hosts from it, for example the CAI host by splitting the base host at the first dot (`<pod>-cai.<rest-of-host>`)."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-007"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Derive every host from the login answer; never string-replace a pod literal

Take the pod base from the v2 `serverUrl` or the v3 `products[].baseApiUrl` and derive service hosts from it, for example the CAI host by splitting the base host at the first dot (`<pod>-cai.<rest-of-host>`). Builders that computed the CAI host by replacing a pod literal (`"<pod1>.<dom1>"` to `"<pod1>-cai.<dom1>"`) silently stopped working when the org moved to another pod, and hard-coded hosts and ids in builders kept pointing at the old org after a migration. The login host is the domain host `https://<domain>.informaticacloud.com`, never the pod host.

# Evidence

Stale builders after an org move still held the old pod's host literals and ids[^evidence]

[^evidence]: Field evidence
