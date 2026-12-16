---
type: "IDMC Lesson"
title: "The agent JVM caches host-name resolution: removing an /etc/hosts override does not take effect for running connections"
description: "A Secure Agent reached a server through a temporary /etc/hosts line pointing at a local tunnel."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-106"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The agent JVM caches host-name resolution: removing an /etc/hosts override does not take effect for running connections

A Secure Agent reached a server through a temporary /etc/hosts line pointing at a local tunnel. After the line and the tunnel were removed, the connection test failed at once with "Connect to <host>:<port> [<host>/127.0.0.1] failed: Connection refused": the running JVM still resolved the name to the old address. A JVM started after the change hung for over 120 s instead (the real address was unreachable). Restart the agent services after changing name resolution, and read the address in the error text before debugging the server.

# Evidence

Same connection, two failure modes with and without the cached mapping (2026-10-19)[^evidence]

[^evidence]: Field evidence
