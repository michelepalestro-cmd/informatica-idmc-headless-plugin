---
type: "IDMC Lesson"
title: "Establish the four gates in order: host, engine, adapter, driver"
description: "A working connection needs four independent things, and each fails with its own error that looks like 'the connection is broken': HOST (RAM, disk, swap, OS libraries, egress, only the engines you need), ENGINE (the serv…"
tags: ["agent", "law"]
x-idmc-id: "L-AGENT-034"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Establish the four gates in order: host, engine, adapter, driver

A working connection needs four independent things, and each fails with its own error that looks like 'the connection is broken': HOST (RAM, disk, swap, OS libraries, egress, only the engines you need), ENGINE (the service selected and RUNNING, not DEPLOYING), ADAPTER (the connector enabled on that runtime environment and deployed to the agent), DRIVER (third-party JDBC jars staged where the connector reads them). Establish them in that order; only then do connection bodies and credentials matter. Read what the error names (engine, `com.informatica.adapter.<x>`, 'Unable to load driver') and fix that gate.

# Evidence

Gate order from several bring-ups; the four error signatures observed 2026-07-26 to 2026-09-28[^evidence]

[^evidence]: Field evidence
