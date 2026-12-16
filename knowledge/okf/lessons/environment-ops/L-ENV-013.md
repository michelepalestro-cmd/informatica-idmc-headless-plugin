---
type: "IDMC Lesson"
title: "Verify the fix and your own access; trust the provider API over its CLI"
description: "After changing a firewall, a unit file or a permission, re-test the thing that was broken and the access you rely on; confirm a firewall actually filters by probing a port you did not allow; close anything opened tempor…"
tags: ["environment-ops", "process", "401"]
x-idmc-id: "L-ENV-013"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify the fix and your own access; trust the provider API over its CLI

After changing a firewall, a unit file or a permission, re-test the thing that was broken and the access you rely on; confirm a firewall actually filters by probing a port you did not allow; close anything opened temporarily in the same session. A CLI can hold its own stale stored credential and return `401 Unable to authenticate you` while the token you were given is valid: test the token against the provider's REST API before believing the CLI. Some clouds have no remote-exec API at all (console, exec and run routes 404; user data immutable, 405), so plan SSH or the provider's web console for an agent install.

# Evidence

Environment-trap and bootstrap rules[^evidence]

[^evidence]: Field evidence
